from langchain_core.messages import SystemMessage, HumanMessage

from app.llm import get_llm
from app.agent.models import RouteDecision
from app.agent.prompts import ROUTER_SYSTEM_PROMPT


def route(question: str) -> RouteDecision:
    # Initialize Groq with temperature 0
    llm = get_llm(temperature=0)

    # Make the LLM return a structured Pydantic response
    structured_llm = llm.with_structured_output(RouteDecision)

    # Send the routing instructions and user's question
    result = structured_llm.invoke([
        SystemMessage(content=ROUTER_SYSTEM_PROMPT),
        HumanMessage(content=question)
    ])

    return result