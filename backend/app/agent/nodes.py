from app.agent.state import AgentState
from app.agent.router import route
from app.retriever import get_retriever
from app.agent.grader import grade
from app.agent.web_search import search_web
from app.agent.rewriter import rewrite
from app.agent.generator import (
    generate_from_docs,
    generate_from_web,
    generate_direct
)


def route_node(state: AgentState) -> dict:
    """Decide whether the question needs document retrieval or a direct answer."""

    decision = route(state["question"])

    return {
        "route": decision.route,
        "search_question": state["question"]
    }


def retrieve_kb_node(state: AgentState) -> dict:
    """Retrieve relevant documents from the knowledge base."""

    retriever = get_retriever()
    documents = retriever.invoke(state["search_question"])

    return {
        "documents": documents,
        "kb_relevant": None
    }


def grade_kb_node(state: AgentState) -> dict:
    """Check whether retrieved knowledge-base documents are relevant."""

    result = grade(
        state["question"],
        state["documents"]
    )

    return {
        "kb_relevant": result.relevant
    }


def web_search_node(state: AgentState) -> dict:
    """Search the web when knowledge-base documents are not relevant."""

    results = search_web(state["search_question"])

    return {
        "documents": results,
        "web_relevant": None
    }


def grade_web_node(state: AgentState) -> dict:
    """Check whether web search results are relevant."""

    result = grade(
        state["question"],
        state["documents"]
    )

    return {
        "web_relevant": result.relevant
    }


def generate_from_docs_node(state: AgentState) -> dict:
    """Generate an answer using relevant documents."""

    answer = generate_from_docs(
        state["question"],
        state["documents"]
    )

    return {
        "answer": answer,
        "source": "knowledge_base"
    }


def generate_direct_node(state: AgentState) -> dict:
    """Generate a direct answer without document retrieval."""

    answer = generate_direct(state["question"])

    return {
        "answer": answer,
        "source": "direct"
    }


def generate_from_web_node(state: AgentState) -> dict:
    """Generate an answer using Tavily web search results."""

    answer = generate_from_web(
        state["question"],
        state["documents"]
    )

    sources = [
        {
            "title": result.get("title", ""),
            "url": result.get("url", "")
        }
        for result in state["documents"]
    ]

    return {
        "answer": answer,
        "source": "web",
        "sources": sources
    }


def rewrite_node(state: AgentState) -> dict:
    """Rewrite the search question for one retrieval retry."""

    rewritten_question = rewrite(state["search_question"])

    return {
        "search_question": rewritten_question,
        "retry_count": state["retry_count"] + 1
    }


def insufficient_node(state: AgentState) -> dict:
    """Return an honest response when sufficient evidence is unavailable."""

    return {
        "answer": (
            "I could not find enough relevant information "
            "to answer your question reliably."
        ),
        "source": "none",
        "sources": []
    }