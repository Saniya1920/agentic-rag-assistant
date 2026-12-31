from langchain_pinecone import PineconeVectorStore

from app.config import PINECONE_INDEX_NAME
from app.embeddings import get_embeddings


def get_vectorstore():
    """Connect to the existing Pinecone index."""

    embeddings = get_embeddings()

    vectorstore = PineconeVectorStore(
        index_name=PINECONE_INDEX_NAME,
        embedding=embeddings
    )

    return vectorstore


if __name__ == "__main__":

    print("Connecting to Pinecone...")

    vectorstore = get_vectorstore()

    print("Pinecone connection successful!")
    print("Index name:", PINECONE_INDEX_NAME)