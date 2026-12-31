from langchain_pinecone import PineconeEmbeddings

from app.config import EMBEDDING_MODEL


def get_embeddings():
    """Create the embedding model that runs on Pinecone's servers."""

    # PineconeEmbeddings reads PINECONE_API_KEY from the environment.
    # Importing app.config above already loaded it from your .env file.
    embeddings = PineconeEmbeddings(model=EMBEDDING_MODEL)

    return embeddings


if __name__ == "__main__":

    print("Contacting Pinecone embedding service...")

    embeddings = get_embeddings()

    sample_text = "Artificial Intelligence helps machines learn from data."

    vector = embeddings.embed_query(sample_text)

    print("Embedding model:", EMBEDDING_MODEL)
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])
    print("Embedding test successful!")