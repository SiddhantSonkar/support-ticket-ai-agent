from langgraph.graph import StateGraph, START, END

from app.graph.state import SupportState

from app.agents.triage_agent import triage_ticket
from app.tools.sla_engine import calculate_sla
from app.agents.investigation_agent import investigate_ticket
from app.agents.resolution_agent import generate_resolution
from app.tools.escalation_engine import decide_escalation

from app.models.ticket import TicketTriage
from app.models.sla import SLADecision
from app.models.investigation import InvestigationResult
from app.models.resolution import ResolutionResult


# ==================================================
# TRIAGE NODE
# ==================================================

def triage_node(
    state: SupportState,
):
    triage = triage_ticket(
        state["ticket_text"]
    )

    return {
        "triage": triage.model_dump(),
        "final_status": "triaged",
    }


# ==================================================
# SLA NODE
# ==================================================

def sla_node(
    state: SupportState,
):
    triage = TicketTriage.model_validate(
        state["triage"]
    )

    sla = calculate_sla(
        triage
    )

    return {
        "sla": sla.model_dump(),
        "final_status": "sla_assigned",
    }


# ==================================================
# INVESTIGATION NODE
# ==================================================

def investigation_node(
    state: SupportState,
):
    triage = TicketTriage.model_validate(
        state["triage"]
    )

    investigation = investigate_ticket(
        customer_id=state["customer_id"],
        ticket_text=state["ticket_text"],
        triage=triage,
    )

    return {
        "investigation": (
            investigation.model_dump()
        ),
        "final_status": "investigated",
    }


# ==================================================
# RESOLUTION NODE
# ==================================================

def resolution_node(
    state: SupportState,
):
    triage = TicketTriage.model_validate(
        state["triage"]
    )

    investigation = (
        InvestigationResult.model_validate(
            state["investigation"]
        )
    )

    resolution = generate_resolution(
        ticket_text=state["ticket_text"],
        triage=triage,
        investigation=investigation,
    )

    return {
        "resolution": resolution,
        "final_status": "resolution_generated",
    }


# ==================================================
# ESCALATION NODE
# ==================================================

def escalation_node(
    state: SupportState,
):
    triage = TicketTriage.model_validate(
        state["triage"]
    )

    sla = SLADecision.model_validate(
        state["sla"]
    )

    investigation = (
        InvestigationResult.model_validate(
            state["investigation"]
        )
    )

    resolution = (
        ResolutionResult.model_validate(
            state["resolution"]
        )
    )

    decision = decide_escalation(
        triage=triage,
        sla=sla,
        investigation=investigation,
        resolution=resolution,
    )

    return {
        "escalation": decision.model_dump(),
        "final_status": decision.decision,
    }


# ==================================================
# GRAPH
# ==================================================

builder = StateGraph(
    SupportState
)


builder.add_node(
    "triage",
    triage_node,
)

builder.add_node(
    "sla",
    sla_node,
)

builder.add_node(
    "investigation",
    investigation_node,
)

builder.add_node(
    "resolution",
    resolution_node,
)

builder.add_node(
    "escalation",
    escalation_node,
)


builder.add_edge(
    START,
    "triage",
)

builder.add_edge(
    "triage",
    "sla",
)

builder.add_edge(
    "sla",
    "investigation",
)

builder.add_edge(
    "investigation",
    "resolution",
)

builder.add_edge(
    "resolution",
    "escalation",
)

builder.add_edge(
    "escalation",
    END,
)


support_graph = builder.compile()