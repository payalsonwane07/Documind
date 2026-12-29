# DocuMind: Electrical Maintenance & Safety Assistant

An AI chatbot for facility teams. It answers electrical maintenance, troubleshooting, protection,
safety and calculation questions in English, Hindi and Hinglish, using only the documents in
`documents/`, and shows the source of every answer. Built with Codex for the Build with Codex One-Month Challenge.

## Problem it solves
Facility engineers waste time searching manuals for electrical answers. DocuMind gives a quick,
source-backed answer with a safety reminder, and says "not in the documents" instead of guessing.

## Features
- Chat-only assistant with a fixed electrical knowledge base (no upload)
- Answers with source file and page
- English / Hindi / Hinglish questions and replies
- Safety rules built in (LOTO, no bypassing protection)
- LLM provider switchable from `.env` only (Gemini, Groq or any OpenAI-compatible API)

## Tech stack
Python, PyMuPDF, sentence-transformers (multilingual, local), ChromaDB, Streamlit, OpenAI-compatible LLM API

## Setup
1. `git clone <your-repo-url>` and `cd documind`
2. `python -m venv venv` and activate it
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your own key (Gemini or Groq)
5. `python ingest.py` (builds the index from `documents/`)
6. `streamlit run app.py`

## Change the LLM provider
Edit only `LLM_BASE_URL`, `LLM_API_KEY` and `LLM_MODEL` in `.env`. No code change needed.

## Run tests
`pip install -r requirements-dev.txt` then `pytest -q`

## Add knowledge
Put new `.md`, `.txt` or `.pdf` files in `documents/` and run `python ingest.py` again.

## Evaluate the chatbot
Ask the questions in `test_questions.md` and compare with `test_answer_key.md`.

## Live demo
<add your Streamlit link here>

## Built with Codex: lifecycle
Understand, Plan, Build, Test, Review, Document, Ship, Automate. See `CHALLENGE_CHECKLIST.md` and `EVIDENCE_LOG.md`.

## Disclaimer
General guidance for educational use. Follow your site SOP, equipment manuals and the local electrical code,
and involve a qualified engineer for real electrical work.
