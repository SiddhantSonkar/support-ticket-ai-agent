from typing import List
from pydantic import BaseModel


class InvestigationResult(BaseModel):
    probable_cause: str
    evidence: List[str]
    customer_impact: str
    recommended_action: str
    requires_engineering: bool
    confidence: float