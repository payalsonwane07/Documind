from pathlib import Path

import pymupdf


# Read supported documents into page records.
def load_documents(documents_dir: str | Path = Path(__file__).resolve().parent.parent / "documents") -> list[dict]:
    records = []
    for path in sorted(Path(documents_dir).rglob("*")):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            with pymupdf.open(path) as document:
                for page_number, page in enumerate(document, start=1):
                    records.append({"text": page.get_text(), "source_file": path.name, "page": page_number})
        elif suffix in {".md", ".txt"}:
            records.append({"text": path.read_text(encoding="utf-8"), "source_file": path.name, "page": 1})
    return records
