from app.agent.graph import agent_graph


def ask_question(question: str):
    """Send a question to the Agentic RAG graph."""

    initial_state = {
        "question": question,
        "search_question": question,
        "route": "",
        "documents": [],
        "kb_relevant": None,
        "web_relevant": None,
        "source": "",
        "retry_count": 0,
        "answer": "",
        "sources": []
    }

    result = agent_graph.invoke(initial_state)

    print("\nAssistant:", result["answer"])
    print("Source:", result["source"])
    print("Retry count:", result["retry_count"])

    if result["sources"]:
        print("\nSources:")

        for source in result["sources"]:
            print("-", source["title"])
            print(" ", source["url"])


def main():
    print("=" * 50)
    print("       AGENTIC RAG - TERMINAL CHAT")
    print("=" * 50)
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            ask_question(question)

        except Exception as e:
            print("\nSomething went wrong:", str(e))


if __name__ == "__main__":
    main()