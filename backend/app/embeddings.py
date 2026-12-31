from langchain_huggingface import HuggingFaceEmbeddings
from app.config import EMBEDDING_MODEL


def get_embeddings():
    """Create and return the HuggingFace embedding model."""

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings


if __name__ == "__main__":

    print("Loading embedding model...")

    embeddings = get_embeddings()

    sample_text = "Artificial Intelligence helps machines learn from data."

    vector = embeddings.embed_query(sample_text)

    print("Embedding model:", EMBEDDING_MODEL)
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])
    print("Embedding test successful!")