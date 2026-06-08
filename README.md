<h1 align="center">AI-Powered Document Approval Workflow</h1>

<p align="center">
  <b>n8n orchestration + a LangChain LLM pipeline that reads incoming documents, extracts structured data, validates it, and routes it for approval.</b>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white">
  <img alt="LangChain" src="https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white">
  <img alt="n8n" src="https://img.shields.io/badge/n8n-EA4B71?logo=n8n&logoColor=white">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green">
</p>

---

## 📖 Overview
Enterprise teams spend hours manually reading documents (invoices, forms, requests), copying fields into systems, and routing them for approval. This project is a compact, original reference for automating that flow:

1. A document arrives through an **n8n** webhook.
2. A **LangChain** pipeline calls an LLM to extract structured fields into a typed **Pydantic** schema.
3. Deterministic **business rules** validate the data and decide auto-approve vs. human review.
4. The result is routed and a notification is sent.

> **Note:** This is a simplified, original demo of enterprise document-automation patterns. It contains no proprietary code or confidential data.

## 🏗️ Architecture

```mermaid
flowchart LR
    A[Document arrives] -->|n8n webhook| B[LangChain extraction]
    B --> C{Business rules}
    C -->|valid & under threshold| D[Auto-approve + notify]
    C -->|needs review| E[Route to human reviewer]
```

## ✨ Features
- LLM-based extraction into a **typed schema** (vendor, invoice no., date, totals, line items)
- **Deterministic validation** (required fields, total reconciliation, approval thresholds)
- **n8n workflow** for end-to-end orchestration
- **Fail-fast configuration** — required secrets are validated at startup
- Clean, testable module boundaries

## 🧰 Tech Stack
`Python 3.11+` · `LangChain` · `OpenAI-compatible LLM` · `Pydantic` · `n8n`

## 🚀 Getting Started
```bash
git clone https://github.com/kalecaner/ai-automation-workflow.git
cd ai-automation-workflow
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then add your API key
python -m src.main samples/invoice_sample.txt
```

## 🔒 Configuration
All secrets are read from `.env` (git-ignored, never committed). See `.env.example`:

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | API key for the LLM provider |
| `LLM_MODEL` | Model name (default `gpt-4o-mini`) |
| `AUTO_APPROVE_THRESHOLD` | Max amount eligible for auto-approval |

## 📁 Project Structure
```
src/
  config.py     # env loading + fail-fast validation
  models.py     # typed invoice schema (Pydantic)
  extract.py    # LangChain extraction pipeline
  approval.py   # business rules
  main.py       # CLI entry point
workflows/
  invoice-approval.json   # n8n workflow export
samples/
  invoice_sample.txt
```

## 📝 License
MIT — see [LICENSE](LICENSE).

---
<sub>🇹🇷 n8n ve LangChain ile belge (örn. fatura) okuyup yapılandırılmış veri çıkaran, doğrulayan ve onaya yönlendiren bir kurumsal otomasyon referansı. Gerçek/gizli veri ya da kod içermez.</sub>
