from functools import lru_cache

from sentence_transformers import SentenceTransformer


# Load the locally available model once, on first use.
@lru_cache(maxsize=1)
def _get_model() -> SentenceTransformer:
    return SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2", local_files_only=True)


# Return one embedding vector per input text.
def get_embeddings(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []
    return _get_model().encode(texts, convert_to_numpy=True).tolist()
