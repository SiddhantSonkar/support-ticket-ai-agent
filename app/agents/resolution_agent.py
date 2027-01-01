import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from app.models.ticket import TicketTriage
from app.models.investigation import InvestigationResult
from app.models.resolution import ResolutionResult
from app.rag.retriever import retrieve_articles


load_dotenv()


client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)


def generate_resolution(
    ticket_text: str,
    triage: TicketTriage,
    investigation: InvestigationResult,
) -> dict:
    """
    Generate a validated resolution plan using
    investigation results and internal knowledge.
    """

    articles = retrieve_articles(
        category=triage.category,
        query=(
            ticket_text
            + " "
            + investigation.probable_cause
        ),
        top_k=2,
    )

    knowledge_context = "\n\n".join(
        [
            (
                f"ARTICLE ID: {article['id']}\n"
                f"TITLE: {article['title']}\n"
                f"CONTENT: {article['content']}"
            )
            for article in articles
        ]
    )

    prompt = f"""
You are a senior technical support operations engineer.

Create a safe and practical resolution plan
for this customer incident.

CUSTOMER TICKET:

{ticket_text}

TRIAGE RESULT:

{triage.model_dump_json(indent=2)}

INVESTIGATION RESULT:

{investigation.model_dump_json(indent=2)}

INTERNAL KNOWLEDGE BASE:

{knowledge_context}

Rules:

- Use only the supplied information.
- Do not invent customer or system state.
- Prefer actions supported by the knowledge base.
- Never request passwords, API keys, or secrets.
- Clearly identify when escalation is required.
- Critical production incidents should be escalated.
- Separate immediate and long-term actions.
- customer_response must be professional and ready
  to send to the customer.
- confidence must be between 0 and 1.

Return ONLY valid JSON:

{{
    "resolution_summary": "...",
    "immediate_actions": [
        "...",
        "..."
    ],
    "long_term_actions": [
        "..."
    ],
    "customer_response": "...",
    "escalate": true,
    "escalation_team": "API Engineering",
    "knowledge_articles": [
        "kb_api_001"
    ],
    "confidence": 0.95
}}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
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

    raw_result = (
        response
        .choices[0]
        .message
        .content
    )

    if not raw_result:
        raise ValueError(
            "Resolution Agent returned an empty response."
        )

    parsed_result = json.loads(
        raw_result
    )

    validated = (
        ResolutionResult.model_validate(
            parsed_result
        )
    )

    return {
        **validated.model_dump(),
        "retrieved_articles": articles,
    }