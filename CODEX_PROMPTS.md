# Paste these into Codex ONE AT A TIME, in the same project chat. Test and git commit after each step.
# Never paste your API key into Codex. Keys stay only in .env.

## Step 1 - Check setup (Understand / Plan)
Read PROJECT.md and AGENTS.md. Check that requirements.txt matches the stack. Tell me the commands to create a virtual environment and install the requirements. Do not create any files.

## Step 2 - Loader (Build)
Create backend/loader.py: a function that reads every .pdf (PyMuPDF, page by page), .md and .txt file in the documents/ folder and returns a list of {text, source_file, page}. For .md and .txt use page 1. Only this file.

## Step 3 - Chunker (Build)
Create backend/chunker.py: split each text into chunks of about 500 tokens with 50 overlap. For .md files prefer splitting at "## " headings so one Q&A stays together where possible. Keep source_file and page with every chunk. Only this file.

## Step 4 - Embeddings (Build)
Create backend/embeddings.py: load sentence-transformers `paraphrase-multilingual-MiniLM-L12-v2` and a function that returns embeddings for a list of texts. Only this file.

## Step 5 - Vector store (Build)
Create backend/vector_store.py using ChromaDB: a PersistentClient stored in data/chroma, one collection using cosine distance. Add a function that rebuilds the collection from chunks (delete the old one first, so there are no duplicates), passing embeddings from backend/embeddings.py and keeping source_file and page as metadata, and a search function returning the top-k chunks. Only this file.

## Step 6 - Ingest script (Build)
Create ingest.py: use loader, chunker, embeddings and vector_store to read everything in documents/ and save the index to data/. Print how many files and chunks were processed. Only this file.

## Step 7 - Q&A with switchable LLM (Build)
Create backend/qa.py: given a question, load the index, get the top 4 chunks, read prompts/system_prompt.txt, and call the LLM using the OpenAI Python SDK with base_url=LLM_BASE_URL, api_key=LLM_API_KEY and model=LLM_MODEL, all read from environment variables (.env via python-dotenv, or Streamlit secrets when deployed). Do not hardcode any provider. Use temperature 0.2. Return the answer and the sources (file name and page). If the API returns a rate limit or quota error, return a friendly message: "Limit reached, please try again in a few minutes." Do not read or print the .env contents. Only this file.

## Step 8 - Chat UI (Build)
Create app.py with Streamlit: chat interface only (no upload button). Show the title "DocuMind: Electrical Maintenance & Safety Assistant", chat history, the answer and the sources. If the index in data/ is missing, build it automatically from documents/ at startup (cached), so the app also works on Streamlit Cloud. Show a small note: "General guidance. Follow your site SOP and local electrical code."

## Step 9 - Tests (Test)
Create tests/test_loader.py and tests/test_chunker.py using pytest. Use tiny temporary files (tmp_path). Do not call any LLM and do not load sentence-transformers. Run pytest -q and show the output. Only these test files (fix source files only if a real bug is found, and tell me).

## Step 9b - Evaluate (Test, you do this)
Run the app and ask the questions in test_questions.md. Compare with test_answer_key.md and note results in EVIDENCE_LOG.md. If many answers are wrong, tell Codex which question failed and ask it to check retrieval (chunking and top-k) in the relevant backend file only.

## Step 10 - README check (Document)
Read README.md and compare it with the real code and commands. Fix anything that is wrong or missing in README.md only.

## Step 11 - Deploy (Ship)
Check that the project can be deployed on Streamlit Community Cloud (requirements.txt complete, app.py as the entry point, index built at startup, LLM_BASE_URL / LLM_API_KEY / LLM_MODEL read from Streamlit secrets). List any problems and fix them. Then give me the exact deployment steps, including which three secrets to add in the Streamlit settings.

## Step 12 - Review (Review)
(You do this on GitHub) Push a branch, open a Pull Request, and comment: @codex review
Then paste the review comments into Codex and ask: "Fix these review findings, smallest changes only."

## Step 13 - Automate
Check .github/workflows/tests.yml. Make sure it runs pytest successfully on push. Fix only that file if needed. (Optional: suggest one Codex scheduled task, for example a weekly check that every file in documents/ is ingested without errors.)

## FINAL - Evidence pack (do this last, in this SAME chat)
Help me generate a codex evidence pack of all the things that we did on this project. Every chat, every response, time, model, effort, token, codex capability, etc.

## When an error appears
Paste the full error and write: "Fix this error, only in <file name>." (Do not paste your API key.)
