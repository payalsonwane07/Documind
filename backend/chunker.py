import re
from pathlib import Path


# Split text into overlapping windows while preserving original whitespace.
def _split_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    tokens = list(re.finditer(r"\w+|[^\w\s]", text))
    chunks = []
    start = 0
    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))
        chunks.append(text[tokens[start].start():tokens[end - 1].end()])
        if end == len(tokens):
            break
        start = end - overlap
    return chunks


# Chunk page records, keeping Markdown heading sections together when possible.
def chunk_documents(records: list[dict], chunk_size: int = 500, overlap: int = 50) -> list[dict]:
    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("Require chunk_size > 0 and 0 <= overlap < chunk_size")
    chunks = []
    for record in records:
        text = record["text"]
        sections = [text]
        if Path(record["source_file"]).suffix.lower() == ".md":
            sections = re.split(r"(?m)(?=^## )", text)
        for section in sections:
            for part in _split_text(section, chunk_size, overlap):
                chunks.append({"text": part, "source_file": record["source_file"], "page": record["page"]})
    return chunks
