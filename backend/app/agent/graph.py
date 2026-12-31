from langgraph.graph import StateGraph, START, END

from app.agent.state import AgentState
from app.agent.nodes import (
    route_node,
    retrieve_kb_node,
    grade_kb_node,
    web_search_node,
    grade_web_node,
    generate_from_docs_node,
    generate_direct_node,
    generate_from_web_node,
    rewrite_node,
    insufficient_node
)

from app.config import MAX_RETRIES


# Decide where the question should go after routing
def route_decision(state: AgentState) -> str:
    if state["route"] == "retrieve":
        return "retrieve_kb"

    return "generate_direct"


# Decide what to do after grading knowledge-base documents
def kb_decision(state: AgentState) -> str:
    if state["kb_relevant"]:
        return "generate_from_docs"

    return "web_search"


# Decide what to do after grading web results
def web_decision(state: AgentState) -> str:
    if state["web_relevant"]:
        return "generate_from_web"

    if state["retry_count"] < MAX_RETRIES:
        return "rewrite"

    return "insufficient"


# Create the graph
workflow = StateGraph(AgentState)


# Register all ten nodes
workflow.add_node("route_question", route_node)
workflow.add_node("retrieve_kb", retrieve_kb_node)
workflow.add_node("grade_kb", grade_kb_node)
workflow.add_node("web_search", web_search_node)
workflow.add_node("grade_web", grade_web_node)
workflow.add_node("generate_from_docs", generate_from_docs_node)
workflow.add_node("generate_direct", generate_direct_node)
workflow.add_node("generate_from_web", generate_from_web_node)
workflow.add_node("rewrite", rewrite_node)
workflow.add_node("insufficient", insufficient_node)


# Define the starting point
workflow.add_edge(START, "route_question")


# Connect the router to the appropriate path
workflow.add_conditional_edges(
    "route_question",
    route_decision,
    {
        "retrieve_kb": "retrieve_kb",
        "generate_direct": "generate_direct"
    }
)


# Connect knowledge-base retrieval and grading
workflow.add_edge("retrieve_kb", "grade_kb")

workflow.add_conditional_edges(
    "grade_kb",
    kb_decision,
    {
        "generate_from_docs": "generate_from_docs",
        "web_search": "web_search"
    }
)


# Connect web search and grading
workflow.add_edge("web_search", "grade_web")

workflow.add_conditional_edges(
    "grade_web",
    web_decision,
    {
        "generate_from_web": "generate_from_web",
        "rewrite": "rewrite",
        "insufficient": "insufficient"
    }
)


# After rewriting, retrieve documents again
workflow.add_edge("rewrite", "retrieve_kb")


# Connect all answer-producing nodes to END
workflow.add_edge("generate_direct", END)
workflow.add_edge("generate_from_docs", END)
workflow.add_edge("generate_from_web", END)
workflow.add_edge("insufficient", END)


# Compile the graph
agent_graph = workflow.compile()


if __name__ == "__main__":
    print("Agentic RAG graph compiled successfully!")