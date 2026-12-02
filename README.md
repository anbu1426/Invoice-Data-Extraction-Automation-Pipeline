# Invoice-Data-Extraction-Automation-Pipeline
# JARVIS — Multi-Tenant Executive AI Assistant & Invoice Intelligence System

An end-to-end, event-driven AI Executive Assistant built with **n8n**, **Python (PyMuPDF + Tesseract OCR)** on **Hugging Face Spaces**, **Google Workspace APIs**, **Telegram Bot API**, and a **React/Tailwind Executive Web Portal**.

Designed for multi-tenant executive operations, JARVIS automates PDF invoice extraction, mathematical tax reconciliation across 8-tab accounting workbooks, inbox triage, voice-to-text commands, and daily executive briefings—secured via cryptographic **HMAC-SHA256** request signing.

---

## System Architecture

```text
┌───────────────────────────┐       ┌──────────────────────────────────┐
│  Executive Web Portal     │       │  Telegram Bot (Text / Voice / PDF)│
│  (React + Web Crypto API) │       │  & Google Drive Auto-Watcher      │
└─────────────┬─────────────┘       └────────────────┬─────────────────┘
              │ HMAC-SHA256 Signed Requests          │
              ▼                                      ▼
┌──────────────────────────────────────────────────────────────────────┐
│                   JARVIS — MASTER ROUTER (n8n)                       │
│  • Webhook Gateways (Upload / History / AI Command)                  │
│  • Multi-Modal Switch (PDF / Voice Note / Text / /register)          │
│  • Scheduled 8:00 AM Daily Executive Briefing Trigger                │
└──────┬─────────────────────┬─────────────────────┬───────────────────┘
       │                     │                     │
       ▼                     ▼                     ▼
┌──────────────┐   ┌──────────────────┐   ┌────────────────────────────┐
│ Sub - Auth   │   │ Sub - Invoice    │   │ Sub - Jarvis Brain         │
│ Guard        │   │ OCR & Parse      │   │ (AI Agent + Tool Calling)  │
│              │   │                  │   │                            │
│ • Key Lookup │   │ • Hugging Face   │   │ • Gmail Inbox Triage       │
│ • HMAC-SHA256│   │   OCR Service    │   │ • Safe Reply Drafting      │
│ • Tenant ID  │   │ • LLM Extraction │   │ • Live Spend Queries       │
└──────────────┘   │ • Math Audit     │   │ • Voice Transcription      │
                   └────────┬─────────┘   └────────────────────────────┘
                            │
                            ▼
                 ┌────────────────────┐
                 │ Sub - Invoice      │
                 │ Storage            │
                 │                    │
                 │ • 8-Tab Accounting │
                 │   Workbook Sync    │
                 │ • Gmail Audit Log  │
                 │ • Telegram Alert   │
                 └────────────────────┘
```

---

## Key Features

### 1. Multi-Tenant Onboarding & Cryptographic Security (`Sub - Auth Guard`)
* **Self-Service Provisioning (`/register Name | email`):** Generates a cryptographically random `JRV-...` Access Key via Telegram, prevents duplicate registrations, provisions an isolated Google Drive folder, clones an 8-tab master accounting template (`AllianceAir_Assistant_Invoice_Template`), shares permissions automatically, and delivers credentials via Telegram and Gmail.
* **Zero-Trust Request Verification:** Every web API call (`jarvis-upload`, `jarvis-history`, `jarvis-command`) is signed client-side using the browser's native **Web Crypto API (`HMAC-SHA256`)** with timestamp replay protection and verified server-side before routing data to the user's isolated spreadsheet.
* **Two-Tier Web Authentication:** One-time Access Key activation paired with a local 4-digit Quick PIN for frictionless daily access.

### 2. Hybrid Cloud OCR & Mathematical Invoice Auditing (`Sub - Invoice OCR & Parse`)
* **Custom Python OCR Microservice:** Hosted on Hugging Face Spaces (`Gradio` + `PyMuPDF` + `Tesseract`), featuring row-aligned coordinate extraction (`native` PDF text extraction with automatic 300-DPI grayscale `OCR` fallback for scanned receipts).
* **Structured Extraction & Audit Guardrails:** Parses vendor details, invoice numbers, dates, line items, and tax breakdowns (`CGST/SGST/IGST`), enforcing programmatic math verification (`Subtotal + Tax == Grand Total`) and currency normalization (`INR ₹`).

### 3. Automated 8-Sheet Bookkeeping & Notifications (`Sub - Invoice Storage`)
* Routes extracted data across **8 structured accounting tabs** (`Invoices`, `Documents`, `Pages`, `Line_Items`, `Tax_Summary`, `Parties`, `Payments`, `Audit_Log`) inside the authenticated user's private Google Sheet.
* Dispatches formatted HTML audit tables via **Gmail** and instant summary pings via **Telegram** tagged with full submitter accountability.

### 4. Multi-Modal AI Executive Brain (`Sub - Jarvis Brain`)
* **Natural Language & Voice Commands:** Supports typed queries and **Telegram voice notes** (transcribed via Gemini Audio) to summarize unread emails, draft safe Gmail replies without auto-sending, and query live invoice spend.
* **Proactive Daily Briefings:** Automated 8:00 AM IST cron trigger summarizing urgent inbox items and logged financial activity.
* **Global Error Telemetry (`Jarvis - Global Error Handler`):** Catches unexpected runtime failures across sub-workflows and dispatches structured diagnostic alerts while filtering expected auth rejections.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Orchestration & Workflows** | n8n (Modular Sub-Workflows, Webhooks, Cron, Error Triggers) |
| **OCR Microservice** | Python 3, PyMuPDF (`fitz`), Tesseract OCR, Pillow, Gradio, Hugging Face Spaces |
| **AI & Multi-Modal Reasoning** | Google Gemini (`gemini-2.5-flash` / Audio Transcription), n8n Tools Agent |
| **Frontend Portal** | React, TypeScript, Tailwind CSS, Web Crypto API (`HMAC-SHA256`) |
| **Data & Integrations** | Google Sheets API, Google Drive API, Gmail API, Telegram Bot API |

---

## Repository Structure

```text
jarvis-executive-ai-assistant/
├── README.md
├── workflows/
│   ├── 01-jarvis-master-router.json          # Main webhook, Telegram & schedule router
│   ├── 02-sub-auth-guard.json                # HMAC-SHA256 & multi-tenant key verification
│   ├── 03-sub-invoice-ocr-parse.json         # Base64 encoding, OCR API & LLM parser
│   ├── 04-sub-invoice-storage.json           # 8-sheet persistence, Gmail & Telegram alerts
│   ├── 05-sub-jarvis-brain.json              # Tool-calling AI Agent (Gmail + Sheets)
│   └── 06-jarvis-global-error-handler.json   # Centralized workflow error alerting
├── ocr-service/
│   ├── app.py                                # Hugging Face Gradio + PyMuPDF/Tesseract API
│   └── requirements.txt                      # Python dependencies
└── docs/
    ├── architecture.png                      # System architecture overview
    └── dashboard-preview.png                 # Executive web portal screenshot
```

---

## Setup & Deployment

These instructions will be provided soon... As soon as we complete our final testing of the interface and the workflow.
