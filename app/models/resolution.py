from typing import List
from pydantic import BaseModel, Field


class ResolutionResult(BaseModel):
    resolution_summary: str

    immediate_actions: List[str]

    long_term_actions: List[str]

    customer_response: str

    escalate: bool

    escalation_team: str

    knowledge_articles: List[str]

    confidence: float = Field(
        ge=0.0,
        le=1.0
    )