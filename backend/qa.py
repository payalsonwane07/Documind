import os
from pathlib import Path

from dotenv import load_dotenv
from openai import APIError, APIStatusError, OpenAI, RateLimitError

from .vector_store import search

PROJECT_DIR = Path(__file__).resolve().parent.parent
LIMIT_MESSAGE = "Limit reached, please try again in a few minutes."


# Read settings from environment variables, with Streamlit secrets as a fallback.
def _get_settings() -> tuple[str, str, str]:
    load_dotenv(PROJECT_DIR / ".env")
    names = ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL")
    settings = {name: os.getenv(name) for name in names}
    if not all(settings.values()):
        import streamlit as st

        try:
            for name in names:
                if not settings[name]:
                    settings[name] = st.secrets.get(name)
        except FileNotFoundError:
            pass
    if not all(settings.values()):
        raise ValueError("LLM settings are missing.")
    return settings["LLM_BASE_URL"], settings["LLM_API_KEY"], settings["LLM_MODEL"]


# Answer a question using the four closest indexed chunks and their sources.
def ask_question(question: str) -> tuple[str, list[dict]]:
    chunks = search(question, k=4)
    if not chunks:
        return "Not in the documents.", []

    sources = []
    context = []
    for chunk in chunks:
        source = {"source_file": chunk["source_file"], "page": chunk["page"]}
        if source not in sources:
            sources.append(source)
        context.append(f'{source["source_file"]}, page {source["page"]}\n{chunk["text"]}')

    system_prompt = (PROJECT_DIR / "prompts" / "system_prompt.txt").read_text(encoding="utf-8")
    try:
        base_url, api_key, model = _get_settings()
        with OpenAI(base_url=base_url, api_key=api_key) as client:
            response = client.chat.completions.create(
                model=model,
                temperature=0.2,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": "Document excerpts:\n" + "\n\n".join(context) + "\n\nQuestion: " + question},
                ],
            )
        return response.choices[0].message.content or "", sources
    except RateLimitError:
        return LIMIT_MESSAGE, sources
    except APIStatusError as error:
        if error.status_code == 429 or "quota" in str(error).lower():
            return LIMIT_MESSAGE, sources
        return "Unable to get an answer right now. Please try again later.", sources
    except APIError:
        return "Unable to get an answer right now. Please try again later.", sources
    except ValueError:
        return "The LLM settings are missing or invalid.", sources
