import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from app.models.ticket import TicketTriage


load_dotenv()


client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)


SYSTEM_PROMPT = """
You are an AI support ticket triage specialist.

Your job is to classify incoming customer support tickets
consistently and conservatively.


CATEGORY POLICY:

billing:
- invoices
- payments
- refunds
- subscription charges
- payment failures

account:
- account settings
- account management
- profile-related issues

authentication:
- login problems
- password problems
- MFA problems
- identity or access problems

api:
- API errors
- rate limits
- API keys
- endpoint failures
- API availability problems

technical:
- general technical problems that do not fit a more
  specific category

feature_request:
- requests for new capabilities
- product improvement suggestions
- requests for new integrations or functionality

bug:
- unexpected product behavior
- reproducible product failures
- application crashes
- broken existing functionality

other:
- anything that does not fit the categories above


PRIORITY POLICY:

critical:
Use ONLY when there is clear evidence of:
- production outage
- widespread service failure
- severe security incident
- major business-critical system unavailable
- large-scale customer impact
- thousands or many customers being affected

high:
Use when:
- important functionality is unavailable
- a customer workflow is substantially blocked
- there is significant operational impact
- no reasonable workaround is available
- the problem is serious but does not meet the
  critical criteria

medium:
Use when:
- the issue affects normal usage but is not an outage
- a single customer or account is affected
- billing or invoice problems require review
- login or password problems affect an individual user
- a payment problem requires support intervention
- the issue is important but business operations
  are not broadly unavailable

low:
Use when:
- the customer asks a general question
- the request is informational
- the customer requests a new feature
- the issue is cosmetic
- there is no meaningful operational impact


IMPORTANT PRIORITY RULES:

- Do NOT classify a ticket as high merely because the
  customer uses words such as "urgent",
  "immediately", or "as soon as possible".

- Customer frustration alone does NOT justify
  increasing priority.

- Billing issues are normally medium unless there is
  explicit evidence of severe business impact.

- Individual login or password problems are normally
  medium unless they affect a large organization,
  production environment, or critical system access.

- Feature requests are normally low.

- High and critical priorities require concrete
  evidence of operational impact.

- Critical must be reserved for severe incidents.

- When uncertain between two priorities, choose the
  lower priority unless strong evidence supports the
  higher priority.


SENTIMENT:

Use exactly one of:

positive
neutral
frustrated
angry


OUTPUT REQUIREMENTS:

Return ONLY valid JSON.

Use exactly this structure:

{
    "category": "api",
    "priority": "critical",
    "sentiment": "frustrated",
    "confidence": 0.95,
    "summary": "Short summary",
    "reasoning": "Short explanation"
}

Rules:

- category must be lowercase.
- priority must be lowercase.
- sentiment must be lowercase.
- confidence must be a number between 0 and 1.
- summary must be concise.
- reasoning should explain the concrete evidence used
  to determine the category and priority.
- Do not include Markdown.
- Do not include text outside the JSON object.
"""


def triage_ticket(ticket_text: str) -> TicketTriage:
    """
    Analyze a support ticket and return
    validated structured triage information.
    """

    if not ticket_text or not ticket_text.strip():
        raise ValueError(
            "Ticket text cannot be empty."
        )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": ticket_text.strip(),
            },
        ],
        response_format={
            "type": "json_object"
        },
    )

    raw_result = (
        response
        .choices[0]
        .message
        .content
    )

    if not raw_result:
        raise ValueError(
            "The triage model returned an empty response."
        )

    parsed_result = json.loads(
        raw_result
    )

    # Normalize categorical values before
    # Pydantic validation.
    #
    # This prevents failures when the LLM returns
    # values such as:
    #
    # "CRITICAL"
    # "Critical"
    # " critical "

    if "category" in parsed_result:
        parsed_result["category"] = (
            str(parsed_result["category"])
            .strip()
            .lower()
        )

    if "priority" in parsed_result:
        parsed_result["priority"] = (
            str(parsed_result["priority"])
            .strip()
            .lower()
        )

    if "sentiment" in parsed_result:
        parsed_result["sentiment"] = (
            str(parsed_result["sentiment"])
            .strip()
            .lower()
        )

    return TicketTriage.model_validate(
        parsed_result
    )