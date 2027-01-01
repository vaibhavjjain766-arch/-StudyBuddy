import json
import hashlib
from pathlib import Path

from app.embeddings import embed

CACHE_FILE = Path("cache/embeddings_cache.json")


def get_chunk_hash(text):
    """Generate a unique hash for each chunk."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_cache():
    """Load previously saved embeddings."""
    if CACHE_FILE.exists():
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return {}


def save_cache(cache):
    """Save embeddings to a JSON file."""
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(cache, file)


def get_cached_embedding(text):
    """Return cached embedding or generate a new one."""

    cache = load_cache()
    text_hash = get_chunk_hash(text)

    if text_hash in cache:
        return cache[text_hash]

    vector = embed(text, task_type="RETRIEVAL_DOCUMENT")

    cache[text_hash] = vector
    save_cache(cache)

    return vector
import math


def cosine_similarity(vector_a, vector_b):
    """
    Calculate cosine similarity between two vectors.
    """

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    norm_a = math.sqrt(sum(a * a for a in vector_a))
    norm_b = math.sqrt(sum(b * b for b in vector_b))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)
def retrieve(question, top_k=3):
    """
    Find the most relevant note chunks for a question.
    """

    from pathlib import Path
    from app.chunking import chunk_text
    from app.embeddings import embed

    question_vector = embed(
        question,
        task_type="RETRIEVAL_QUERY"
    )

    results = []

    for file_path in Path("notes").glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        chunks = chunk_text(text)

        for chunk in chunks:
            chunk_vector = get_cached_embedding(chunk)

            score = cosine_similarity(
                question_vector,
                chunk_vector
            )

            results.append({
                "text": chunk,
                "source": file_path.name,
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]