from pathlib import Path

import chromadb

from .embeddings import get_embeddings

CHROMA_PATH = Path(__file__).resolve().parent.parent / "data" / "chroma"
COLLECTION_NAME = "documents"


# Open the persistent Chroma client.
def _get_client():
    return chromadb.PersistentClient(path=str(CHROMA_PATH))


# Replace the collection with embeddings and metadata from the supplied chunks.
def rebuild_collection(chunks: list[dict]) -> None:
    client = _get_client()
    names = [item if isinstance(item, str) else item.name for item in client.list_collections()]
    if COLLECTION_NAME in names:
        client.delete_collection(name=COLLECTION_NAME)
    collection = client.create_collection(name=COLLECTION_NAME, metadata={"hnsw:space": "cosine"})
    for start in range(0, len(chunks), 1000):
        batch = chunks[start:start + 1000]
        texts = [chunk["text"] for chunk in batch]
        collection.add(
            ids=[str(index) for index in range(start, start + len(batch))],
            documents=texts,
            embeddings=get_embeddings(texts),
            metadatas=[{"source_file": chunk["source_file"], "page": chunk["page"]} for chunk in batch],
        )


# Return up to k matching chunks for a query.
def search(query: str, k: int = 4) -> list[dict]:
    if k <= 0:
        return []
    collection = _get_client().get_collection(name=COLLECTION_NAME)
    count = collection.count()
    if count == 0:
        return []
    results = collection.query(
        query_embeddings=get_embeddings([query]),
        n_results=min(k, count),
        include=["documents", "metadatas"],
    )
    return [
        {"text": text, "source_file": metadata["source_file"], "page": metadata["page"]}
        for text, metadata in zip(results["documents"][0], results["metadatas"][0])
    ]
