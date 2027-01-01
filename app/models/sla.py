from typing import Literal
from pydantic import BaseModel


class SLADecision(BaseModel):
    priority: Literal[
        "low",
        "medium",
        "high",
        "critical",
    ]

    response_time_minutes: int

    resolution_target_minutes: int

    escalation_required: bool

    escalation_team: str

    owner_team: str

    action_summary: str