from langchain_groq import ChatGroq
from app.config import GROQ_API_KEY, LLM_MODEL


def get_llm(temperature=0):
    """Create and return the Groq language model."""

    llm = ChatGroq(
        model=LLM_MODEL,
        temperature=temperature,
        groq_api_key=GROQ_API_KEY
    )

    return llm


if __name__ == "__main__":

    print("Connecting to Groq...")

    llm = get_llm()

    print("Groq LLM initialized successfully!")

    response = llm.invoke("Hello! Introduce yourself in one sentence.")

    print("\nGroq Response:")
    print(response.content)