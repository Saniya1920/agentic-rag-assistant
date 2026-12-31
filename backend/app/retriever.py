from app.vectorstore import get_vectorstore
from app.config import RETRIEVAL_K


def get_retriever():
    """Create a retriever for searching relevant document chunks."""

    vectorstore = get_vectorstore()

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": RETRIEVAL_K}
    )

    return retriever


if __name__ == "__main__":

    print("Creating retriever...")

    retriever = get_retriever()

    print("Retriever created successfully!")

    query = "What information is available in the knowledge base?"

    print("\nSearching for:", query)

    documents = retriever.invoke(query)

    print("\nRetrieved documents:", len(documents))

    for i, doc in enumerate(documents, start=1):
        print(f"\nDocument {i}:")
        print("Content:", doc.page_content)
        print("Metadata:", doc.metadata)