import spaces
import gradio as gr
import pymupdf
import pytesseract
from pytesseract import Output
from PIL import Image
from operator import itemgetter
import io, uuid, os, gc, statistics, base64, traceback


def rows_from_native(page, y_tol=3.0, gap=8.0):
    raw_words = page.get_text("words")
    if len(raw_words) < 20:
        return None

    get_coords = itemgetter(0, 1, 2, 3, 4)
    words = [get_coords(w) for w in raw_words]
    # Sort by top y0 (index 1) then left x0 (index 0) — zero tuple math!
    words.sort(key=itemgetter(1, 0))

    rows, cur, cur_y = [], [], None
    for w in words:
        x0, y0, x1, y1, txt = w
        y = (y0 + y1) / 2
        if cur_y is None or abs(y - cur_y) <= y_tol:
            cur.append(w)
            cur_y = y if cur_y is None else (cur_y + y) / 2
        else:
            rows.append(cur)
            cur, cur_y = [w], y
    if cur:
        rows.append(cur)

    out = []
    for r in rows:
        r.sort(key=itemgetter(0))
        it = iter(r)
        first_x0, _, prev_x1, _, first_txt = next(it)
        parts = [first_txt]
        for x0, _, x1, _, txt in it:
            parts.append(("\t" if x0 - prev_x1 > gap else " ") + txt)
            prev_x1 = x1
        line = "".join(parts).strip()
        if line:
            out.append(line)
    return "\n".join(out)


def rows_from_ocr(img):
    data = pytesseract.image_to_data(img, lang="eng", config="--psm 6", output_type=Output.DICT)
    words = []
    for txt, left, top, h in zip(data["text"], data["left"], data["top"], data["height"]):
        t = txt.strip()
        if not t or h <= 0:
            continue
        words.append({"t": t, "x": left, "y": top + h / 2, "h": h})
    if not words:
        return ""

    tol = max(statistics.median(w["h"] for w in words) * 0.6, 6)
    words.sort(key=lambda w: (w["y"], w["x"]))
    it = iter(words)
    first_word = next(it)
    lines, cur = [], [first_word]
    for w in it:
        if abs(w["y"] - cur[-1]["y"]) <= tol:
            cur.append(w)
        else:
            lines.append(cur)
            cur = [w]
    lines.append(cur)
    return "\n".join(
        " ".join(x["t"] for x in sorted(line, key=lambda x: x["x"])) for line in lines
    )


def ocr_pdf_json(file_base64: str, file_name: str = "invoice.pdf"):
    try:
        if not file_base64 or not isinstance(file_base64, str):
            return {"error": "Empty file_base64 received by server"}

        if "," in file_base64:
            _, file_base64 = file_base64.split(",", 1)

        pdf_bytes = base64.b64decode(file_base64)
        document_id = "DOC-" + uuid.uuid4().hex[:10]
        pdf_path = f"/tmp/temp_{document_id}.pdf"

        with open(pdf_path, "wb") as f:
            f.write(pdf_bytes)

        pages = []
        doc = None
        try:
            doc = pymupdf.open(pdf_path)
            for page_number, page in enumerate(doc, start=1):
                text = rows_from_native(page)
                source = "native"
                if not text:
                    pix = page.get_pixmap(dpi=300)
                    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
                    text = rows_from_ocr(img)
                    source = "ocr"
                pages.append({"page_number": page_number, "text": text, "source": source})
        finally:
            if doc is not None:
                doc.close()
            gc.collect()
            try:
                os.remove(pdf_path)
            except (PermissionError, FileNotFoundError):
                pass

        return {
            "document_id": document_id,
            "file_name": file_name,
            "page_count": len(pages),
            "pages": pages,
        }
    except Exception as e:
        return {"error": str(e), "trace": traceback.format_exc()}


@spaces.GPU
def gpu_ping():
    return "OK"


with gr.Blocks() as demo:
    gr.Markdown("## Invoice OCR Service is Running")
    b64_in = gr.Textbox(label="Base64 PDF")
    name_in = gr.Textbox(label="File Name", value="invoice.pdf")
    btn = gr.Button("Extract")
    json_out = gr.JSON(label="OCR Output")
    btn.click(fn=ocr_pdf_json, inputs=[b64_in, name_in], outputs=json_out, api_name="ocr_json")

    ping_btn = gr.Button("Ping", visible=False)
    ping_out = gr.Textbox(visible=False)
    ping_btn.click(fn=gpu_ping, outputs=ping_out)

demo.launch()
