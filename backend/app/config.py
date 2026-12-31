import os
from pathlib import Path
from dotenv import load_dotenv

# Locate the project's root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables from the root .env file
load_dotenv(BASE_DIR / ".env")

# API keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

# Pinecone settings
PINECONE_INDEX_NAME = os.getenv(
    "PINECONE_INDEX_NAME",
    "agentic-rag-e5"
)

# LLM settings
LLM_MODEL = "openai/gpt-oss-120b"

# Embedding model (hosted by Pinecone, so no local model is needed)
EMBEDDING_MODEL = "multilingual-e5-large"
EMBEDDING_DIMENSION = 1024

# Document processing settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retrieval settings
RETRIEVAL_K = 4
MAX_RETRIES = 2

# Frontend CORS settings
ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173"
    ).split(",")
    if origin.strip()
]


def validate_config():
    """Check whether all required API keys are configured."""

    required_keys = {
        "GROQ_API_KEY": GROQ_API_KEY,
        "TAVILY_API_KEY": TAVILY_API_KEY,
        "PINECONE_API_KEY": PINECONE_API_KEY,
        "PINECONE_INDEX_NAME": PINECONE_INDEX_NAME,
    }

    missing = [
        key for key, value in required_keys.items()
        if not value
    ]

    if missing:
        raise ValueError(
            f"Missing configuration: {', '.join(missing)}"
        )

    print("GROQ configured:", bool(GROQ_API_KEY))
    print("TAVILY configured:", bool(TAVILY_API_KEY))
    print("PINECONE configured:", bool(PINECONE_API_KEY))
    print("PINECONE INDEX configured:", bool(PINECONE_INDEX_NAME))


if __name__ == "__main__":
    validate_config()