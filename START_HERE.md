# START HERE - DocuMind (Build with Codex Challenge)

## 0) Install on the laptop (Windows)
- Python: python.org -> Downloads. In the installer TICK "Add python.exe to PATH", then Install Now.
- Git: git-scm.com -> install with default options.
- VS Code, and the Codex extension or app (as you use it).
- Node.js is only needed if you install Codex through the terminal (CLI). Not needed for DocuMind itself.
- Check in a NEW terminal: `python --version` and `git --version`.

## 1) Get your free LLM key (use either one)
- Gemini: aistudio.google.com -> Get API key.
- Groq: console.groq.com -> API Keys (may ask for phone verification).

## 2) Create the .env file (the zip does not contain it on purpose)
1. In VS Code, right-click `.env.example` -> Copy, then Paste.
2. Rename the copy to exactly `.env`.
3. Open `.env`, paste your key after LLM_API_KEY=, save (Ctrl+S).
4. To switch provider later, only change the 3 LLM_ lines (put # before the ones you do not use).
Never paste the key in Codex chat or on GitHub.

## 3) Knowledge base
`documents/` already has 8 knowledge files (69 deep Q&A for facility teams).
You can add more .md / .txt / .pdf files there (only things safe to publish).
`test_questions.md` and `test_answer_key.md` are for testing only; they stay OUTSIDE documents/.

## 4) Build with Codex (all in ONE project chat)
- Open the `documind` folder in VS Code and open Codex. It reads AGENTS.md by itself.
- Open CODEX_PROMPTS.md. Paste Step 1, wait, check, git commit. Then Step 2, 3 ... 13, one at a time.
- Keep EVIDENCE_LOG.md updated and follow CHALLENGE_CHECKLIST.md.

## 5) Run locally
pip install -r requirements.txt
python ingest.py
streamlit run app.py

## 6) Finish
- Last prompt in CODEX_PROMPTS.md = evidence pack (same chat). Save that file.
- Submit the form: GitHub link + evidence pack + live URL / release.

## If you work on a friend's laptop
- Use your own accounts and log out of everything at the end.
- Do not let the browser or Git save your passwords.
- Push the project to GitHub, then delete the `.env` file and delete/regenerate your API key.
