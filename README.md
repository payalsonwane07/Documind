live link: https://documind-ps.streamlit.app/
# DocuMind: Electrical Maintenance & Safety Assistant

DocuMind is a chat-only assistant for facility teams. It retrieves passages from the electrical documents in `documents/` and uses them to answer questions in English, Hindi, or Hinglish. The chat displays source file names and page numbers.

## Features

- Fixed document knowledge base with no upload button
- PDF, Markdown, and text ingestion
- Local multilingual embeddings and a persistent ChromaDB index
- Retrieval of up to four chunks per question
- OpenAI-compatible LLM configuration through environment variables or Streamlit secrets
- Chat history within the current Streamlit session
- Safety reminder and source display

## Requirements

- Python 3.10 or newer (CI uses Python 3.11)
- An OpenAI-compatible API endpoint, API key, and model ID
- Network access for the first embedding-model download and for LLM requests

The embedding model is `paraphrase-multilingual-MiniLM-L12-v2`. The app can populate the local model cache on first startup. The standalone ingestion command expects the model to be available locally.

## Local setup

From the project directory, create and activate a virtual environment. In PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure the three settings for your endpoint.

- `LLM_BASE_URL` is the API base URL.
- `LLM_API_KEY` is the API key.
- `LLM_MODEL` is the model ID.

Keep credentials private and out of Git. Environment variables take precedence over values loaded from the local configuration file.

Start the app from the project directory.

```powershell
streamlit run app.py
```

On startup, the app prepares the embedding model and builds the index if `data/chroma/chroma.sqlite3` is missing. Startup initialization is cached within the app process.

## Add or update documents

Place public `.pdf`, `.md`, or `.txt` files in `documents/`. PDFs are indexed page by page. Markdown and text files use page 1. Markdown sections beginning with `## ` are kept separate where possible.

After the embedding model is available locally, rebuild the index explicitly.

```powershell
python ingest.py
```

Ingestion replaces the existing collection and prints the number of files and chunks processed. The app does not automatically rebuild an existing index when documents change. Do not commit the generated `data/` index or confidential documents.

## Streamlit Cloud

Set `LLM_BASE_URL`, `LLM_API_KEY`, and `LLM_MODEL` in the app's Streamlit secrets. Deploy `app.py` with the project dependencies and public `documents/` and `prompts/` files. The app can download the embedding model on startup and build the index if it is missing. Local index and model caches may be lost when the deployment restarts.

## Tests

CI installs only the lightweight test dependencies and runs the loader and chunker tests.

```powershell
python -m pip install pymupdf numpy pytest
python -m pytest -q
```

These tests use temporary files and do not call the LLM or load the embedding model. GitHub Actions runs them on pushes and pull requests.

## Evaluate the chatbot

Ask the questions in `test_questions.md` and compare the responses with `test_answer_key.md`. These files stay outside `documents/` so they are not indexed.

## Project layout

- `app.py` — Streamlit chat interface
- `ingest.py` — document ingestion and index rebuild
- `backend/` — loading, chunking, embeddings, vector search, and LLM answers
- `documents/` — knowledge base
- `prompts/system_prompt.txt` — system prompt
- `data/chroma/` — generated persistent index
- `tests/` — loader and chunker tests

## Built with Codex

See `CHALLENGE_CHECKLIST.md` and `EVIDENCE_LOG.md` for the project lifecycle and evidence.

## Disclaimer

General guidance. Follow your site SOP and local electrical code. Consult a qualified engineer for electrical work.
