from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def split_documents(documents):
    """Split documents into smaller overlapping chunks."""

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":

    from app.ingestion.loader import load_documents

    print("Loading documents...")

    documents = load_documents()

    print("Original documents:", len(documents))

    chunks = split_documents(documents)

    print("Total chunks created:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i + 1}:")
        print("Content:", chunk.page_content)
        print("Metadata:", chunk.metadata)