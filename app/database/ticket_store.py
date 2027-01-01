import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

TICKETS_PATH = (
    BASE_DIR
    / "data"
    / "support_tickets.json"
)


def load_tickets() -> list[dict]:
    """
    Load support tickets from the local
    JSON dataset.
    """

    if not TICKETS_PATH.exists():
        raise FileNotFoundError(
            f"Ticket dataset not found: "
            f"{TICKETS_PATH}"
        )

    with open(
        TICKETS_PATH,
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)


def get_ticket(
    ticket_id: str,
) -> dict:
    """
    Retrieve a single ticket by ID.
    """

    tickets = load_tickets()

    for ticket in tickets:

        if (
            ticket["ticket_id"]
            == ticket_id
        ):

            return {
                "success": True,
                **ticket,
            }

    return {
        "success": False,
        "error": (
            f"Ticket not found: "
            f"{ticket_id}"
        ),
    }