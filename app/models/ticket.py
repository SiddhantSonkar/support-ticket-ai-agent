from typing import Literal
from pydantic import BaseModel, Field


class TicketTriage(BaseModel):
    category: Literal[
        "billing",
        "account",
        "authentication",
        "api",
        "technical",
        "feature_request",
        "bug",
        "other",
    ]

    priority: Literal[
        "low",
        "medium",
        "high",
        "critical",
    ]

    sentiment: Literal[
        "positive",
        "neutral",
        "frustrated",
        "angry",
    ]

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1",
    )

    summary: str
    reasoning: str