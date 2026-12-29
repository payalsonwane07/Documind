import pytest

from backend.chunker import chunk_documents


# Check overlapping windows and preserved source metadata.
def test_chunk_overlap(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("one two three four five six seven eight", encoding="utf-8")
    record = {"text": path.read_text(encoding="utf-8"), "source_file": path.name, "page": 2}

    chunks = chunk_documents([record], chunk_size=5, overlap=2)

    assert [chunk["text"] for chunk in chunks] == [
        "one two three four five",
        "four five six seven eight",
    ]
    assert all(chunk["source_file"] == "notes.txt" and chunk["page"] == 2 for chunk in chunks)


# Check that short Markdown sections stay together.
def test_markdown_headings(tmp_path):
    path = tmp_path / "faq.md"
    path.write_text("## First\nAnswer one\n## Second\nAnswer two", encoding="utf-8")
    record = {"text": path.read_text(encoding="utf-8"), "source_file": path.name, "page": 1}

    chunks = chunk_documents([record], chunk_size=20, overlap=2)

    assert [chunk["text"] for chunk in chunks] == ["## First\nAnswer one", "## Second\nAnswer two"]
    assert all(chunk["source_file"] == "faq.md" and chunk["page"] == 1 for chunk in chunks)


# Check that invalid window sizes are rejected.
@pytest.mark.parametrize("size, overlap", [(0, 0), (5, -1), (5, 5)])
def test_invalid_window(size, overlap):
    with pytest.raises(ValueError):
        chunk_documents([], chunk_size=size, overlap=overlap)
