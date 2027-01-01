from app.database.ticket_store import load_tickets
from app.agents.triage_agent import triage_ticket


def evaluate_triage() -> dict:
    """
    Evaluate the Triage Agent against
    labeled support tickets.
    """

    tickets = load_tickets()

    results = []

    category_correct = 0
    priority_correct = 0

    for ticket in tickets:

        text = (
            f"Subject: {ticket['subject']}\n\n"
            f"Description: {ticket['description']}"
        )

        prediction = triage_ticket(text)

        predicted_category = (
            prediction.category
            .strip()
            .lower()
        )

        predicted_priority = (
            prediction.priority
            .strip()
            .lower()
        )

        expected_category = (
            ticket["expected_category"]
            .strip()
            .lower()
        )

        expected_priority = (
            ticket["expected_priority"]
            .strip()
            .lower()
        )

        category_match = (
            predicted_category
            == expected_category
        )

        priority_match = (
            predicted_priority
            == expected_priority
        )

        if category_match:
            category_correct += 1

        if priority_match:
            priority_correct += 1

        results.append(
            {
                "ticket_id": ticket["ticket_id"],
                "subject": ticket["subject"],

                "expected_category":
                    expected_category,

                "predicted_category":
                    predicted_category,

                "category_correct":
                    category_match,

                "expected_priority":
                    expected_priority,

                "predicted_priority":
                    predicted_priority,

                "priority_correct":
                    priority_match,

                "confidence":
                    prediction.confidence,
            }
        )

    total = len(tickets)

    category_accuracy = (
        category_correct / total
        if total
        else 0
    )

    priority_accuracy = (
        priority_correct / total
        if total
        else 0
    )

    overall_accuracy = (
        (
            category_correct
            + priority_correct
        )
        / (total * 2)
        if total
        else 0
    )

    return {
        "total_tickets": total,

        "category_correct":
            category_correct,

        "priority_correct":
            priority_correct,

        "category_accuracy":
            category_accuracy,

        "priority_accuracy":
            priority_accuracy,

        "overall_accuracy":
            overall_accuracy,

        "results":
            results,
    }