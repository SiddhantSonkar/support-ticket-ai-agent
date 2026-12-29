# support-ticket-ai-agent
Abstract: Support Ticket Copilot

This project is an AI-assisted customer support system. It drafts replies to incoming support tickets and keeps a human in control of anything uncertain. When a ticket arrives, the system classifies it by category and urgency. It then retrieves relevant passages from a help-center knowledge base using retrieval-augmented generation (RAG). A language model writes a reply grounded only in those passages and cites its sources. A confidence check follows. If retrieval is weak, the answer is missing from the sources, or the customer asks for a person, the ticket goes to a human agent. The agent gets a structured summary and the retrieved context with it. Human agents approve, edit, or reject each draft, and their edits feed back into the test set.

The project is built to demonstrate production habits, not only a working demo. It includes step-by-step tracing and logging, an evaluation suite of 30–50 test tickets scored by code-based, model-based, and human graders, and per-ticket and daily spending limits with a cheaper model for triage. It also includes guardrails, such as no promises of refunds and no personal data in logs.

Tech stack: Python or TypeScript, an LLM API with structured outputs and tool calling, a vector database, Langfuse or LangSmith for tracing, and optionally LangGraph for human-in-the-loop pauses and resumable runs.

Outcome: A working, measurable, cost-controlled agent that shows retrieval, routing, escalation, observability, and evaluation in one portfolio project.