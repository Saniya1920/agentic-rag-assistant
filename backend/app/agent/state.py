from typing import TypedDict, Optional


class AgentState(TypedDict):
    # User's original question (never changes)
    question: str

    # Question used for searching (can be rewritten)
    search_question: str

    # Router decision: retrieve or direct
    route: str

    # Retrieved knowledge-base or web documents
    documents: list

    # Knowledge-base relevance check
    kb_relevant: Optional[bool]

    # Web search relevance check
    web_relevant: Optional[bool]

    # Where the final answer came from
    source: str

    # Number of rewrite attempts
    retry_count: int

    # Final generated answer
    answer: str

    # Sources to display in the frontend
    sources: list