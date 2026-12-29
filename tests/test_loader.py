import pymupdf

from backend.loader import load_documents


# Check that Markdown and text files each produce one page record.
def test_load_text_files(tmp_path):
    (tmp_path / "notes.md").write_text("## Question\nAnswer", encoding="utf-8")
    (tmp_path / "guide.txt").write_text("Plain text", encoding="utf-8")
    (tmp_path / "ignore.csv").write_text("ignored", encoding="utf-8")

    records = load_documents(tmp_path)

    assert records == [
        {"text": "Plain text", "source_file": "guide.txt", "page": 1},
        {"text": "## Question\nAnswer", "source_file": "notes.md", "page": 1},
    ]


# Check that PDF text is returned with one-based page numbers.
def test_load_pdf_pages(tmp_path):
    path = tmp_path / "manual.pdf"
    with pymupdf.open() as document:
        for text in ("First page", "Second page"):
            page = document.new_page()
            page.insert_text((72, 72), text)
        document.save(path)

    records = load_documents(tmp_path)

    assert len(records) == 2
    assert [record["text"].strip() for record in records] == ["First page", "Second page"]
    assert [record["source_file"] for record in records] == ["manual.pdf", "manual.pdf"]
    assert [record["page"] for record in records] == [1, 2]
