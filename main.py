from app.graph.support_graph import support_graph


def main():
    ticket_text = (
        "Our production API has been returning "
        "429 errors since this morning. "
        "Thousands of customer requests are failing "
        "and our service is effectively down. "
        "We need help immediately."
    )

    initial_state = {
        "customer_id": "cust_1001",
        "ticket_text": ticket_text,

        "triage": {},
        "sla": {},
        "investigation": {},
        "resolution": {},
        "escalation": {},

        "final_status": "started",
    }

    result = support_graph.invoke(
        initial_state
    )

    print()
    print("AI SUPPORT OPERATIONS COPILOT")
    print("============================")
    print()

    print("TRIAGE:")
    print(result["triage"])
    print()

    print("SLA:")
    print(result["sla"])
    print()

    print("INVESTIGATION:")
    print(result["investigation"])
    print()

    print("RESOLUTION:")
    print(result["resolution"])
    print()

    print("ESCALATION:")
    print(result["escalation"])
    print()

    print("FINAL STATUS:")
    print(result["final_status"])


if __name__ == "__main__":
    main()