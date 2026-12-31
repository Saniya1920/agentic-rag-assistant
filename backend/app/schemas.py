from typing import Literal

from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    """Validates the question received from the frontend."""

    question: str = Field(
        min_length=1,
        max_length=500,
        description="The user's question",
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Question cannot be empty.")

        return value.strip()


class SourceItem(BaseModel):
    """Represents one source used to generate an answer."""

    title: str
    url: str | None = None


class ChatResponse(BaseModel):
    """Defines the response returned by the API."""

    answer: str

    source: Literal[
        "knowledge_base",
        "web",
        "direct",
        "none",
    ]

    sources: list[SourceItem] = Field(default_factory=list)