from pydantic import BaseModel, Field


class RouteDecision(BaseModel):
    route: str = Field(
        description="Choose either 'retrieve' or 'direct' based on the user's question."
    )


class GradeResult(BaseModel):
    relevant: bool = Field(
        description="Whether the provided documents contain relevant information to answer the question."
    )
    reason: str = Field(
        description="A short explanation for why the documents are relevant or not relevant."
    )