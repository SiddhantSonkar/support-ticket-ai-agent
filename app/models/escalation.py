from typing import Literal, List
from pydantic import BaseModel


class EscalationDecision(BaseModel):
    decision: Literal[
        "auto_safe",
        "human_review",
        "incident_escalation",
    ]

    approval_required: bool

    escalation_required: bool

    escalation_team: str

    reasons: List[str]

    risk_level: Literal[
        "low",
        "medium",
        "high",
        "critical",
    ]

    can_send_customer_response: bool