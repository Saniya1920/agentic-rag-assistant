import logging
import time

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import ChatRequest, ChatResponse
from app.agent.graph import agent_graph
from app.config import ALLOWED_ORIGINS


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Create FastAPI application
app = FastAPI(
    title="Agentic RAG API",
    description="API for our Agentic Retrieval-Augmented Generation application.",
    version="1.0.0",
)


# Configure CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)


# Health check endpoint
@app.get("/health")
def health_check():
    """Check whether the API server is running."""

    return {
        "status": "ok",
        "message": "Agentic RAG API is running successfully!"
    }


# Chat endpoint
@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Receive a question and get an answer from the Agentic RAG agent."""

    start_time = time.time()

    try:
        logger.info("Received chat request.")

        # Prepare the initial agent state
        initial_state = {
            "question": request.question,
            "search_question": request.question,
            "route": "",
            "documents": [],
            "kb_relevant": None,
            "web_relevant": None,
            "source": "",
            "retry_count": 0,
            "answer": "",
            "sources": []
        }

        # Execute the LangGraph agent
        result = agent_graph.invoke(initial_state)

        # Calculate request processing time
        elapsed_time = round(time.time() - start_time, 2)

        logger.info(
            "Chat request completed. Source: %s | Time: %s seconds",
            result["source"],
            elapsed_time
        )

        # Return the structured response
        return ChatResponse(
            answer=result["answer"],
            source=result["source"],
            sources=result.get("sources", [])
        )

    except Exception:
        logger.exception("Error occurred while processing chat request.")

        raise HTTPException(
            status_code=500,
            detail="Sorry, something went wrong while processing your question. Please try again."
        )