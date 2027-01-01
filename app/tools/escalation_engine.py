from app.models.ticket import TicketTriage
from app.models.sla import SLADecision
from app.models.investigation import InvestigationResult
from app.models.resolution import ResolutionResult
from app.models.escalation import EscalationDecision


def decide_escalation(
    triage: TicketTriage,
    sla: SLADecision,
    investigation: InvestigationResult,
    resolution: ResolutionResult,
) -> EscalationDecision:

    reasons = []

    # ----------------------------------------------
    # CRITICAL INCIDENT
    # ----------------------------------------------

    if triage.priority == "critical":

        reasons.append(
            "Ticket is classified as critical."
        )

        if investigation.requires_engineering:
            reasons.append(
                "Investigation requires engineering involvement."
            )

        return EscalationDecision(
            decision="incident_escalation",
            approval_required=True,
            escalation_required=True,
            escalation_team="Incident Response",
            reasons=reasons,
            risk_level="critical",
            can_send_customer_response=False,
        )

    # ----------------------------------------------
    # HIGH PRIORITY
    # ----------------------------------------------

    if triage.priority == "high":

        reasons.append(
            "High-priority ticket requires human review."
        )

        if resolution.escalate:
            reasons.append(
                "Resolution Agent recommends escalation."
            )

        return EscalationDecision(
            decision="human_review",
            approval_required=True,
            escalation_required=(
                resolution.escalate
            ),
            escalation_team=(
                resolution.escalation_team
                if resolution.escalate
                else sla.owner_team
            ),
            reasons=reasons,
            risk_level="high",
            can_send_customer_response=False,
        )

    # ----------------------------------------------
    # LOW CONFIDENCE
    # ----------------------------------------------

    if (
        triage.confidence < 0.80
        or investigation.confidence < 0.80
        or resolution.confidence < 0.80
    ):

        reasons.append(
            "One or more AI decisions have low confidence."
        )

        return EscalationDecision(
            decision="human_review",
            approval_required=True,
            escalation_required=False,
            escalation_team=sla.owner_team,
            reasons=reasons,
            risk_level="medium",
            can_send_customer_response=False,
        )

    # ----------------------------------------------
    # ENGINEERING REQUIRED
    # ----------------------------------------------

    if investigation.requires_engineering:

        reasons.append(
            "Investigation indicates engineering involvement."
        )

        return EscalationDecision(
            decision="human_review",
            approval_required=True,
            escalation_required=True,
            escalation_team=(
                resolution.escalation_team
            ),
            reasons=reasons,
            risk_level="high",
            can_send_customer_response=False,
        )

    # ----------------------------------------------
    # SAFE AUTOMATION
    # ----------------------------------------------

    reasons.append(
        "Ticket is non-critical and all AI confidence scores are acceptable."
    )

    return EscalationDecision(
        decision="auto_safe",
        approval_required=False,
        escalation_required=False,
        escalation_team="Not required",
        reasons=reasons,
        risk_level="low",
        can_send_customer_response=True,
    )