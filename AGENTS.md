# DocuMind - Codex Instructions
Read PROJECT.md first. Codex reads this file automatically.

Rules:
- Do only the task in the prompt. Do not create extra files.
- Use only the libraries listed in requirements.txt.
- LLM settings come ONLY from environment variables: LLM_BASE_URL, LLM_API_KEY, LLM_MODEL (loaded from .env, or from Streamlit secrets when deployed). Use the OpenAI Python SDK with a custom base_url. No provider name or key may be hardcoded, so the provider can be changed by editing .env only.
- Never open, print, copy or mention the contents of .env or any API key.
- Never hardcode the system prompt. Read it from prompts/system_prompt.txt.
- The app has NO upload button. Knowledge comes only from documents/, indexed by ingest.py.
- Handle API errors gracefully: if a rate limit or quota error occurs, show a friendly message ("Limit reached, please try again in a few minutes").
- Keep code simple, with a one-line comment above each function.
- Do not scan the whole repo. Look only at relevant files.

Testing rules:
- Tests live in tests/ and use pytest.
- Tests must NOT call any LLM API or load heavy models (sentence-transformers/torch). Test only loader and chunker logic with tiny temporary inputs.

Git rules:
- Small, clear commits. Never commit .env, data/ index files or API keys.
- documents/ is public: do not add confidential material or full copyrighted standards or books.
- test_questions.md and test_answer_key.md must stay OUTSIDE documents/.

Language rule: the chatbot replies in the user's language (English, Hindi, Hinglish); technical terms stay in English.
