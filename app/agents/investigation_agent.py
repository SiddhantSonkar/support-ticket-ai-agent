import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from app.models.ticket import (
    TicketTriage,
)

from app.models.investigation import (
    InvestigationResult,
)

from app.tools.account_tools import (
    inspect_customer_account,
    inspect_api_limits,
)


load_dotenv()


client = OpenAI(
    api_key=os.getenv(
        "GROQ_API_KEY"
    ),
    base_url=(
        "https://api.groq.com/"
        "openai/v1"
    ),
)


def investigate_ticket(
    customer_id: str,
    ticket_text: str,
    triage: TicketTriage,
) -> InvestigationResult:
    """
    Investigate a ticket using customer
    account and operational context.
    """

    account_context = (
        inspect_customer_account(
            customer_id
        )
    )

    api_context = (
        inspect_api_limits(
            customer_id
        )
    )

    prompt = f"""
You are a senior support investigation agent.

Your job is to investigate a customer support
ticket using the supplied internal account data.

CUSTOMER TICKET:

{ticket_text}

TRIAGE RESULT:

{triage.model_dump_json(indent=2)}

ACCOUNT CONTEXT:

{json.dumps(account_context, indent=2)}

API CONTEXT:

{json.dumps(api_context, indent=2)}

Rules:

- Use ONLY the supplied ticket and internal data.
- Never invent customer information.
- Identify the most probable cause.
- List concrete evidence.
- Describe customer impact.
- Recommend the next operational action.
- Decide whether engineering involvement is required.
- confidence must be between 0 and 1.
- If data is insufficient, say so explicitly.

Return ONLY valid JSON:

{{
    "probable_cause": "...",
    "evidence": [
        "...",
        "..."
    ],
    "customer_impact": "...",
    "recommended_action": "...",
    "requires_engineering": true,
    "confidence": 0.0
}}
"""

    response = (
        client.chat.completions.create(
            model=(
                "openai/gpt-oss-20b"
            ),
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            response_format={
                "type": "json_object"
            },
            temperature=0,
        )
    )

    raw_result = (
        response
        .choices[0]
        .message
        .content
    )

    parsed = json.loads(
        raw_result
    )

    return (
        InvestigationResult
        .model_validate(
            parsed
        )
    )