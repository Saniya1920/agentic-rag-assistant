from pinecone import Pinecone, ServerlessSpec

from app.config import (
    PINECONE_API_KEY,
    PINECONE_INDEX_NAME,
    EMBEDDING_DIMENSION,
)


def create_index():
    """Create the Pinecone index if it does not exist yet."""

    pc = Pinecone(api_key=PINECONE_API_KEY)

    existing = pc.list_indexes().names()

    if PINECONE_INDEX_NAME in existing:
        print(f"Index '{PINECONE_INDEX_NAME}' already exists. Nothing to do.")
        return

    print(f"Creating index '{PINECONE_INDEX_NAME}'...")

    pc.create_index(
        name=PINECONE_INDEX_NAME,
        dimension=EMBEDDING_DIMENSION,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

    print("Index created and ready.")


if __name__ == "__main__":
    create_index()