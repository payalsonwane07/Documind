# DocuMind: Electrical Maintenance & Safety Assistant for Facility Teams

## Problem
Facility and maintenance engineers in a company lose time searching manuals and notes for
electrical answers (troubleshooting, protection settings, maintenance checks, safety steps,
cable and load calculations). DocuMind gives a fast, source-backed answer from the company's
own electrical documents, in English, Hindi or Hinglish, with a safety reminder.

## Users
Facility team engineers, supervisors and technicians (professionals).

## What it does
- Chat-only assistant with a fixed electrical knowledge base (the documents/ folder). No upload.
- Answers only from the documents and shows the source file/page.
- Says "not in the documents" instead of guessing.
- Refuses to help bypass protection and always reminds about safety.

## Stack
- Python 3.10+, PyMuPDF (PDF), sentence-transformers `paraphrase-multilingual-MiniLM-L12-v2` (local embeddings), ChromaDB (local vector database, stored in data/)
- LLM: any OpenAI-compatible API chosen only through .env (LLM_BASE_URL, LLM_API_KEY, LLM_MODEL). Default Gemini, backup Groq.
- UI: Streamlit (chat only)

## Folder structure
```
documind/
  AGENTS.md  PROJECT.md  README.md  START_HERE.md  CODEX_PROMPTS.md
  CHALLENGE_CHECKLIST.md  EVIDENCE_LOG.md
  test_questions.md  test_answer_key.md      (NOT inside documents/)
  requirements.txt  requirements-dev.txt  .env.example  .gitignore
  .github/workflows/tests.yml
  documents/   01..08 knowledge files (.md); more .pdf/.md/.txt can be added
  prompts/system_prompt.txt
  backend/     loader.py chunker.py embeddings.py vector_store.py qa.py
  tests/       pytest tests (loader, chunker)
  ingest.py    documents/ -> index in data/
  app.py       Streamlit chat UI
  data/        generated index (git-ignored)
```

## Flow
1. Admin adds files to documents/ and runs `python ingest.py`.
2. Users open the app and chat.
3. Question -> top 4 chunks -> system prompt + chunks + question -> LLM -> answer + sources.

## Knowledge base topics
Basics and formulas, protection devices, troubleshooting, preventive maintenance,
safety and LOTO, UPS/DG/changeover, cables and load calculation, power factor and energy saving.
