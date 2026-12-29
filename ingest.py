from pathlib import Path

from backend.chunker import chunk_documents
from backend.loader import load_documents
from backend.vector_store import rebuild_collection

DOCUMENTS_DIR = Path(__file__).resolve().parent / "documents"


# Load documents, chunk their text, and rebuild the persistent index.
def main() -> None:
    records = load_documents(DOCUMENTS_DIR)
    chunks = chunk_documents(records)
    rebuild_collection(chunks)
    file_count = len({record["source_file"] for record in records})
    print(f"Processed {file_count} files and {len(chunks)} chunks.")


if __name__ == "__main__":
    main()
