from fastapi.testclient import TestClient

from app.main import app
from app.agent.graph import agent_graph


client = TestClient(app)


def test_health_endpoint():
    """The health endpoint should return HTTP 200."""

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat_endpoint_success(monkeypatch):
    """A valid question should return a structured answer."""

    def mock_invoke(state):
        return {
            "answer": "Hello! How can I help you?",
            "source": "direct",
            "sources": []
        }

    monkeypatch.setattr(agent_graph, "invoke", mock_invoke)

    response = client.post(
        "/api/chat",
        json={"question": "Hello"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["answer"] == "Hello! How can I help you?"
    assert data["source"] == "direct"
    assert data["sources"] == []


def test_empty_question():
    """An empty question should be rejected."""

    response = client.post(
        "/api/chat",
        json={"question": ""}
    )

    assert response.status_code == 422


def test_whitespace_question():
    """A question containing only spaces should be rejected."""

    response = client.post(
        "/api/chat",
        json={"question": "     "}
    )

    assert response.status_code == 422


def test_question_exceeding_max_length():
    """A question longer than 500 characters should be rejected."""

    response = client.post(
        "/api/chat",
        json={"question": "A" * 501}
    )

    assert response.status_code == 422


def test_question_at_max_length(monkeypatch):
    """A question containing exactly 500 characters should be accepted."""

    def mock_invoke(state):
        return {
            "answer": "Question received successfully.",
            "source": "direct",
            "sources": []
        }

    monkeypatch.setattr(agent_graph, "invoke", mock_invoke)

    response = client.post(
        "/api/chat",
        json={"question": "A" * 500}
    )

    assert response.status_code == 200


def test_agent_error_returns_friendly_message(monkeypatch):
    """An agent failure should return a friendly HTTP 500 response."""

    def mock_invoke(state):
        raise RuntimeError("Simulated internal error")

    monkeypatch.setattr(agent_graph, "invoke", mock_invoke)

    response = client.post(
        "/api/chat",
        json={"question": "Hello"}
    )

    assert response.status_code == 500

    assert response.json()["detail"] == (
        "Sorry, something went wrong while processing your question. "
        "Please try again."
    )