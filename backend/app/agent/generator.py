from langchain_core.messages import SystemMessage, HumanMessage

from app.llm import get_llm
from app.agent.prompts import RAG_SYSTEM_PROMPT, DIRECT_SYSTEM_PROMPT


def generate_from_docs(question: str, documents: list) -> str:
    """Generate an answer using retrieved knowledge-base documents."""

    llm = get_llm(temperature=0.3)

    context = "\n\n".join(
        document.page_content for document in documents
    )

    response = llm.invoke([
        SystemMessage(content=RAG_SYSTEM_PROMPT),
        HumanMessage(
            content=f"Question: {question}\n\nKnowledge Base Context:\n{context}"
        )
    ])

    return response.content.strip()


def generate_from_web(question: str, search_results: list) -> str:
    """Generate an answer using Tavily web search results."""

    llm = get_llm(temperature=0.3)

    context = "\n\n".join(
        f"Title: {result.get('title', '')}\n"
        f"URL: {result.get('url', '')}\n"
        f"Content: {result.get('content', '')}"
        for result in search_results
    )

    response = llm.invoke([
        SystemMessage(content=RAG_SYSTEM_PROMPT),
        HumanMessage(
            content=f"Question: {question}\n\nWeb Search Results:\n{context}"
        )
    ])

    return response.content.strip()


def generate_direct(question: str) -> str:
    """Generate a direct answer without retrieving documents or searching the web."""

    llm = get_llm(temperature=0.3)

    response = llm.invoke([
        SystemMessage(content=DIRECT_SYSTEM_PROMPT),
        HumanMessage(content=question)
    ])

    return response.content.strip()
