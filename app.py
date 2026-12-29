from pathlib import Path

import streamlit as st
from sentence_transformers import SentenceTransformer

from backend.embeddings import _get_model
from backend.qa import ask_question
from ingest import main as build_index

INDEX_FILE = Path(__file__).resolve().parent / "data" / "chroma" / "chroma.sqlite3"


# Prepare the embedding model and build the index once per app process if needed.
@st.cache_resource
def initialize_index() -> bool:
    try:
        _get_model()
    except OSError:
        SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
        _get_model()
    if not INDEX_FILE.exists():
        build_index()
    return True


# Display an answer's source files and pages.
def show_sources(sources: list[dict]) -> None:
    if sources:
        with st.expander("Sources"):
            for source in sources:
                st.write(f'{source["source_file"]}, page {source["page"]}')


st.title("DocuMind: Electrical Maintenance & Safety Assistant")
st.caption("General guidance. Follow your site SOP and local electrical code.")

try:
    with st.spinner("Preparing the document index..."):
        initialize_index()
except Exception:
    st.error("Could not initialize the document index. Check the documents and model availability.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            show_sources(message.get("sources", []))

if question := st.chat_input("Ask about the electrical documents"):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Finding an answer..."):
            answer, sources = ask_question(question)
        st.markdown(answer)
        show_sources(sources)
    st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})
