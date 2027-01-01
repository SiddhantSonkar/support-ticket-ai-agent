from app.models.ticket import TicketTriage
from app.models.sla import SLADecision


def calculate_sla(
    triage: TicketTriage,
) -> SLADecision:

    priority = triage.priority
    category = triage.category


    if priority == "critical":

        response_time = 15
        resolution_target = 120
        escalation_required = True

    elif priority == "high":

        response_time = 60
        resolution_target = 480
        escalation_required = True

    elif priority == "medium":

        response_time = 240
        resolution_target = 1440
        escalation_required = False

    else:

        response_time = 480
        resolution_target = 2880
        escalation_required = False


    team_mapping = {
        "billing": "Billing Operations",
        "account": "Customer Operations",
        "authentication": "Identity & Access",
        "api": "API Engineering",
        "technical": "Technical Support",
        "feature_request": "Product",
        "bug": "Engineering",
        "other": "General Support",
    }


    owner_team = team_mapping.get(
        category,
        "General Support",
    )


    if priority == "critical":

        escalation_team = (
            "Incident Response"
        )

    elif priority == "high":

        escalation_team = (
            owner_team
        )

    else:

        escalation_team = (
            "Not required"
        )


    action_summary = (
        f"Route ticket to {owner_team}. "
        f"Initial response required within "
        f"{response_time} minutes."
    )

    if escalation_required:

        action_summary += (
            f" Escalate to {escalation_team}."
        )


    return SLADecision(
        priority=priority,
        response_time_minutes=(
            response_time
        ),
        resolution_target_minutes=(
            resolution_target
        ),
        escalation_required=(
            escalation_required
        ),
        escalation_team=(
            escalation_team
        ),
        owner_team=(
            owner_team
        ),
        action_summary=(
            action_summary
        ),
    )