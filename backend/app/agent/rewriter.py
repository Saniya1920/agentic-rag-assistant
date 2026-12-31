from langchain_core.messages import SystemMessage, HumanMessage

from app.llm import get_llm
from app.agent.prompts import REWRITER_SYSTEM_PROMPT


def rewrite(question: str) -> str:
    """Rewrite a question to make retrieval more effective."""

    llm = get_llm(temperature=0)

    response = llm.invoke([
        SystemMessage(content=REWRITER_SYSTEM_PROMPT),
        HumanMessage(content=question)
    ])

    return response.content.strip()