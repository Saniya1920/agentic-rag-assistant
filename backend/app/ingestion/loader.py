from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_documents(data_dir=None):
    """Load all PDF and TXT documents from the data directory."""

    documents = []

    data_path = (
        Path(data_dir).resolve()
        if data_dir
        else Path(__file__).resolve().parents[3] / "data"
    )

    for file_path in data_path.iterdir():

        if file_path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file_path))
            documents.extend(loader.load())

        elif file_path.suffix.lower() == ".txt":
            loader = TextLoader(str(file_path), encoding="utf-8")
            documents.extend(loader.load())

    return documents


if __name__ == "__main__":

    print("Loading documents...")

    docs = load_documents()

    print("Total document pages/sections:", len(docs))

    if docs:
        print("\nSample document:")
        print("Content:", docs[0].page_content[:300])
        print("Metadata:", docs[0].metadata)
    else:
        print("No PDF or TXT documents found.")