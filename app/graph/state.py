from typing import Any, Dict, TypedDict


class SupportState(TypedDict):
    customer_id: str
    ticket_text: str

    triage: Dict[str, Any]
    sla: Dict[str, Any]
    investigation: Dict[str, Any]
    resolution: Dict[str, Any]
    escalation: Dict[str, Any]

    final_status: str