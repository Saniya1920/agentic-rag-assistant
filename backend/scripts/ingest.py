import hashlib

from app.ingestion.loader import load_documents
from app.ingestion.splitter import split_documents
from app.vectorstore import get_vectorstore


def ingest_documents():
    """Load, split, and store documents in Pinecone."""

    print("Loading documents...")

    documents = load_documents()
    print("Documents loaded:", len(documents))

    if not documents:
        print("No documents found. Nothing to ingest.")
        return

    print("\nSplitting documents...")

    chunks = split_documents(documents)
    print("Total chunks:", len(chunks))

    if not chunks:
        print("No chunks created. Nothing to ingest.")
        return

    # Generate stable IDs to avoid duplicate records on reruns.
    ids = []

    for i, chunk in enumerate(chunks):
        source = chunk.metadata.get("source", "unknown")

        unique_text = f"{source}:{i}:{chunk.page_content}"

        chunk_id = hashlib.sha256(
            unique_text.encode("utf-8")
        ).hexdigest()

        ids.append(chunk_id)

    print("\nConnecting to Pinecone...")

    vectorstore = get_vectorstore()

    print("Uploading chunks to Pinecone...")

    uploaded_ids = vectorstore.add_documents(
        documents=chunks,
        ids=ids
    )

    print("\nIngestion completed successfully!")
    print("Chunks uploaded:", len(uploaded_ids))
    print("Sample vector ID:", uploaded_ids[0])


if __name__ == "__main__":
    ingest_documents()