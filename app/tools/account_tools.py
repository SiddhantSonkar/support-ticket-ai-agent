from app.database.customer_store import (
    get_customer,
)


def inspect_customer_account(
    customer_id: str,
) -> dict:
    """
    Retrieve operational context for
    a customer account.
    """

    return get_customer(
        customer_id
    )


def inspect_api_limits(
    customer_id: str,
) -> dict:
    """
    Check API usage against the customer's
    configured rate limit.
    """

    customer = get_customer(
        customer_id
    )

    if not customer["success"]:

        return customer

    limit_value = customer[
        "api_rate_limit"
    ]

    usage = customer[
        "current_api_usage"
    ]

    exceeded = (
        usage > limit_value
    )

    utilization_percent = round(
        (usage / limit_value) * 100,
        2,
    )

    return {
        "success": True,
        "customer_id": customer_id,
        "api_rate_limit": limit_value,
        "current_api_usage": usage,
        "utilization_percent": (
            utilization_percent
        ),
        "rate_limit_exceeded": exceeded,
    }