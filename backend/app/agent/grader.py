from langchain_core.messages import SystemMessage, HumanMessage

from app.llm import get_llm
from app.agent.models import GradeResult
from app.agent.prompts import GRADER_SYSTEM_PROMPT


def grade(question: str, documents: list) -> GradeResult:
    """Check whether the supplied evidence is relevant to the question."""

    llm = get_llm(temperature=0)

    structured_llm = llm.with_structured_output(GradeResult)

    # Support both LangChain Documents and Tavily search dictionaries
    context = "\n\n".join(
        (
            f"Title: {doc.get('title', '')}\n"
            f"URL: {doc.get('url', '')}\n"
            f"Content: {doc.get('content', '')}"
        )
        if isinstance(doc, dict)
        else doc.page_content
        for doc in documents
    )

    result = structured_llm.invoke([
        SystemMessage(content=GRADER_SYSTEM_PROMPT),
        HumanMessage(
            content=f"Question: {question}\n\nDocuments:\n{context}"
        )
    ])

    return result