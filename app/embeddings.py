from config.settings import get_gemini_client

# Gemini embedding model
EMBEDDING_MODEL = "gemini-embedding-001"


def embed(text, task_type="RETRIEVAL_DOCUMENT"):
    """
    Convert text into a numerical embedding vector.
    """

    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    try:
        client = get_gemini_client()

        response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=text,
            config={
                "task_type": task_type
            }
        )

        return response.embeddings[0].values

    except Exception as error:
        raise RuntimeError(
            f"Embedding generation failed: {error}"
        ) from error