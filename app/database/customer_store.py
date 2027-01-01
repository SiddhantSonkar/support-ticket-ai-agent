CUSTOMERS = {
    "cust_1001": {
        "customer_name": "Acme Labs",
        "plan": "pro",
        "account_status": "active",
        "payment_status": "paid",
        "api_rate_limit": 10000,
        "current_api_usage": 15400,
        "subscription_updated": True,
    },

    "cust_1002": {
        "customer_name": "Nova Systems",
        "plan": "starter",
        "account_status": "active",
        "payment_status": "paid",
        "api_rate_limit": 2000,
        "current_api_usage": 1250,
        "subscription_updated": False,
    },

    "cust_1003": {
        "customer_name": "Bright Commerce",
        "plan": "pro",
        "account_status": "active",
        "payment_status": "failed",
        "api_rate_limit": 10000,
        "current_api_usage": 4300,
        "subscription_updated": True,
    },
}


def get_customer(
    customer_id: str,
) -> dict:

    customer = CUSTOMERS.get(
        customer_id
    )

    if not customer:

        return {
            "success": False,
            "error": (
                f"Customer not found: "
                f"{customer_id}"
            ),
        }

    return {
        "success": True,
        "customer_id": customer_id,
        **customer,
    }