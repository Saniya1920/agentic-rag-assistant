from types import SimpleNamespace

from app.agent.graph import (
    agent_graph,
    route_decision,
    kb_decision,
    web_decision
)
from app.config import MAX_RETRIES


# ==========================================
# PART 1: BASIC GRAPH TESTS (D5)
# ==========================================

def test_graph_compiles():
    """Check whether the LangGraph workflow is compiled."""

    assert agent_graph is not None


def test_route_to_retrieval():
    """Questions requiring documents should go to retrieval."""

    state = {"route": "retrieve"}

    assert route_decision(state) == "retrieve_kb"


def test_route_to_direct():
    """General questions should go to direct answering."""

    state = {"route": "direct"}

    assert route_decision(state) == "generate_direct"


def test_relevant_kb_documents():
    """Relevant KB documents should generate an answer."""

    state = {"kb_relevant": True}

    assert kb_decision(state) == "generate_from_docs"


def test_irrelevant_kb_documents():
    """Irrelevant KB documents should trigger web search."""

    state = {"kb_relevant": False}

    assert kb_decision(state) == "web_search"


def test_relevant_web_results():
    """Relevant web results should generate an answer."""

    state = {"web_relevant": True}

    assert web_decision(state) == "generate_from_web"


def test_retry_when_web_results_are_irrelevant():
    """The agent should retry if attempts are still available."""

    state = {
        "web_relevant": False,
        "retry_count": MAX_RETRIES - 1
    }

    assert web_decision(state) == "rewrite"


def test_stop_when_retries_are_exhausted():
    """The agent should stop when the retry limit is reached."""

    state = {
        "web_relevant": False,
        "retry_count": MAX_RETRIES
    }

    assert web_decision(state) == "insufficient"


# ==========================================
# COMMON TEST STATE
# ==========================================

def create_initial_state(question):
    """Create the initial state required by the graph."""

    return {
        "question": question,
        "search_question": "",
        "route": "",
        "documents": [],
        "kb_relevant": None,
        "web_relevant": None,
        "source": "",
        "retry_count": 0,
        "answer": "",
        "sources": []
    }


# ==========================================
# PART 2: MOCKED GRAPH TESTS (D6)
# ==========================================


def test_full_graph_knowledge_base_answer(monkeypatch):
    """The graph should answer using relevant KB documents."""

    from app.agent import nodes

    monkeypatch.setattr(
        nodes,
        "route",
        lambda question: SimpleNamespace(route="retrieve")
    )

    class MockRetriever:
        def invoke(self, question):
            return ["Python is a programming language."]

    monkeypatch.setattr(
        nodes,
        "get_retriever",
        lambda: MockRetriever()
    )

    monkeypatch.setattr(
        nodes,
        "grade",
        lambda question, documents:
            SimpleNamespace(relevant=True)
    )

    monkeypatch.setattr(
        nodes,
        "generate_from_docs",
        lambda question, documents:
            "Python is a programming language."
    )

    result = agent_graph.invoke(
        create_initial_state("What is Python?")
    )

    assert result["answer"] == "Python is a programming language."
    assert result["source"] == "knowledge_base"


def test_full_graph_web_fallback(monkeypatch):
    """The graph should use web search when KB documents are irrelevant."""

    from app.agent import nodes

    monkeypatch.setattr(
        nodes,
        "route",
        lambda question: SimpleNamespace(route="retrieve")
    )

    class MockRetriever:
        def invoke(self, question):
            return ["Unrelated knowledge-base document."]

    monkeypatch.setattr(
        nodes,
        "get_retriever",
        lambda: MockRetriever()
    )

    grade_calls = {"count": 0}

    def mock_grade(question, documents):
        grade_calls["count"] += 1

        # First grading: KB is irrelevant.
        # Second grading: Web results are relevant.
        return SimpleNamespace(
            relevant=grade_calls["count"] == 2
        )

    monkeypatch.setattr(nodes, "grade", mock_grade)

    web_results = [
        {
            "title": "Python Official Documentation",
            "url": "https://docs.python.org/",
            "content": "Python is a programming language."
        }
    ]

    monkeypatch.setattr(
        nodes,
        "search_web",
        lambda query: web_results
    )

    monkeypatch.setattr(
        nodes,
        "generate_from_web",
        lambda question, documents:
            "Python is a programming language."
    )

    result = agent_graph.invoke(
        create_initial_state("What is Python?")
    )

    assert result["answer"] == "Python is a programming language."
    assert result["source"] == "web"
    assert result["sources"] == [
        {
            "title": "Python Official Documentation",
            "url": "https://docs.python.org/"
        }
    ]


def test_full_graph_insufficient_evidence(monkeypatch):
    """The graph should return an honest message when no evidence is found."""

    from app.agent import nodes

    monkeypatch.setattr(
        nodes,
        "route",
        lambda question: SimpleNamespace(route="retrieve")
    )

    retrieval_calls = {"count": 0}
    web_calls = {"count": 0}
    rewrite_calls = {"count": 0}

    class MockRetriever:
        def invoke(self, question):
            retrieval_calls["count"] += 1
            return ["Irrelevant document."]

    monkeypatch.setattr(
        nodes,
        "get_retriever",
        lambda: MockRetriever()
    )

    # Every document and web result is irrelevant.
    monkeypatch.setattr(
        nodes,
        "grade",
        lambda question, documents:
            SimpleNamespace(relevant=False)
    )

    def mock_search(query):
        web_calls["count"] += 1

        return [
            {
                "title": "Unrelated result",
                "url": "https://example.com",
                "content": "Unrelated information."
            }
        ]

    monkeypatch.setattr(nodes, "search_web", mock_search)

    def mock_rewrite(question):
        rewrite_calls["count"] += 1
        return "Rewritten search question"

    monkeypatch.setattr(nodes, "rewrite", mock_rewrite)

    result = agent_graph.invoke(
        create_initial_state(
            "What is the serial number of the first computer on Mars?"
        )
    )

    assert result["source"] == "none"

    assert "could not find enough relevant information" in (
        result["answer"].lower()
    )

    assert result["retry_count"] == MAX_RETRIES
    assert rewrite_calls["count"] == MAX_RETRIES
    assert retrieval_calls["count"] == MAX_RETRIES + 1
    assert web_calls["count"] == MAX_RETRIES + 1
    assert result["sources"] == []


def test_full_graph_rewrite_and_retry(monkeypatch):
    """The graph should rewrite the question and retry successfully."""

    from app.agent import nodes

    monkeypatch.setattr(
        nodes,
        "route",
        lambda question: SimpleNamespace(route="retrieve")
    )

    retrieval_queries = []

    class MockRetriever:
        def invoke(self, question):
            retrieval_queries.append(question)
            return ["Irrelevant knowledge-base document."]

    monkeypatch.setattr(
        nodes,
        "get_retriever",
        lambda: MockRetriever()
    )

    grade_calls = {"count": 0}

    def mock_grade(question, documents):
        grade_calls["count"] += 1

        # First attempt:
        # KB irrelevant, web irrelevant.
        #
        # Second attempt:
        # KB irrelevant, web relevant.
        return SimpleNamespace(
            relevant=grade_calls["count"] == 4
        )

    monkeypatch.setattr(nodes, "grade", mock_grade)

    web_queries = []

    def mock_search(query):
        web_queries.append(query)

        return [
            {
                "title": "Python Documentation",
                "url": "https://docs.python.org/",
                "content": "Python programming language."
            }
        ]

    monkeypatch.setattr(nodes, "search_web", mock_search)

    rewrite_calls = {"count": 0}

    def mock_rewrite(question):
        rewrite_calls["count"] += 1
        return "Improved Python search question"

    monkeypatch.setattr(nodes, "rewrite", mock_rewrite)

    monkeypatch.setattr(
        nodes,
        "generate_from_web",
        lambda question, documents:
            "Python is a programming language."
    )

    result = agent_graph.invoke(
        create_initial_state("Tell me about Python.")
    )

    assert result["source"] == "web"
    assert result["answer"] == "Python is a programming language."

    # Verify exactly one rewrite happened.
    assert rewrite_calls["count"] == 1
    assert result["retry_count"] == 1

    # Verify retrieval happened again with the rewritten question.
    assert len(retrieval_queries) == 2
    assert retrieval_queries[1] == "Improved Python search question"

    # Verify web search also happened twice.
    assert len(web_queries) == 2
    assert web_queries[1] == "Improved Python search question"