# 🎧 AI Support Operations Copilot

An enterprise-style multi-agent AI system for automating and assisting customer support operations.

The system analyzes incoming support tickets, classifies their priority and category, assigns SLA targets, investigates probable causes using customer and operational data, retrieves relevant knowledge, generates resolution plans, and decides whether the case can be handled automatically or requires human approval.

The project also includes an evaluation framework for measuring agent classification performance and demonstrating evaluation-driven prompt improvement.

---

## 🖥️ Application Preview

### Critical Incident — Human Approval Required

![Critical Incident Workflow](assets/critical-incident.png)

### Low-Risk Feature Request — Auto Safe

![Auto Safe Feature Request](assets/auto-safe-feature-request.png)

### Agent Evaluation Dashboard

![Agent Evaluation Dashboard](assets/evaluation-dashboard.png)

---

## 🚀 Key Features

- 🧠 AI-powered ticket triage
- 🏷️ Automatic category classification
- 🚨 Priority and risk assessment
- ⏱️ SLA assignment and intelligent routing
- 🔎 Automated incident investigation
- 📚 Knowledge retrieval
- 🛠️ AI-generated resolution plans
- ✉️ Customer response drafting
- 🚨 Automated escalation decisions
- 👤 Human-in-the-loop approval
- 🧪 Agent evaluation framework
- 📈 Evaluation-driven prompt optimization
- 🖥️ Interactive Streamlit interface

---

## 🏗️ System Architecture

The application uses a multi-stage support operations workflow:

```text
                    ┌──────────────────────┐
                    │    Support Ticket    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     Triage Agent     │
                    │                      │
                    │ Category             │
                    │ Priority             │
                    │ Sentiment            │
                    │ Confidence           │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      SLA Engine      │
                    │                      │
                    │ Response Time        │
                    │ Resolution Target    │
                    │ Owner Team           │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Investigation Agent  │
                    │                      │
                    │ Customer Context     │
                    │ Operational Signals  │
                    │ Probable Cause       │
                    │ Impact Analysis      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Knowledge Retrieval  │
                    │                      │
                    │ Relevant Support KB  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │  Resolution Agent    │
                    │                      │
                    │ Resolution Plan      │
                    │ Customer Draft       │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Escalation Engine    │
                    │                      │
                    │ Risk Evaluation      │
                    │ Automation Decision  │
                    └──────────┬───────────┘
                               │
                    ┌──────────┴───────────┐
                    │                      │
                    ▼                      ▼
          ┌──────────────────┐   ┌──────────────────┐
          │    Auto Safe     │   │  Human Approval  │
          │                  │   │                  │
          │ Automated Path   │   │ Review / Escalate│
          └──────────────────┘   └──────────────────┘
```

---

## 🤖 Agent Workflow

### 1. Triage Agent

The Triage Agent analyzes an incoming support ticket and produces structured output including:

- category
- priority
- sentiment
- confidence
- summary
- reasoning

Example:

```json
{
  "category": "api",
  "priority": "critical",
  "sentiment": "frustrated",
  "confidence": 0.98,
  "summary": "API returning 429 errors causing production outage"
}
```

---

### 2. SLA Engine

The SLA engine converts the ticket classification into operational routing decisions.

For example:

```text
Priority: Critical
Response Target: 15 minutes
Resolution Target: 120 minutes
Owner Team: API Engineering
```

The SLA policy is deterministic so operational constraints remain predictable even when AI agents are involved.

---

### 3. Investigation Agent

The Investigation Agent combines the ticket with available customer and operational context.

It determines:

- probable cause
- supporting evidence
- customer impact
- recommended action
- engineering requirement
- investigation confidence

Example investigation:

```text
Probable Cause:
Exceeded API rate limit

Evidence:
api_rate_limit = 10000
current_api_usage = 15400
utilization_percent = 154%
rate_limit_exceeded = true
```

---

### 4. Knowledge Retrieval

The system retrieves relevant support knowledge based on the ticket category and investigation context.

Example retrieved article:

```text
API Rate Limit Exceeded

When a customer receives HTTP 429 responses,
verify current API usage against the configured
account rate limit and apply appropriate mitigation.
```

Retrieved knowledge is provided to the Resolution Agent as additional grounding context.

---

### 5. Resolution Agent

The Resolution Agent combines:

- original ticket
- triage result
- investigation result
- retrieved knowledge

to produce:

- resolution summary
- immediate actions
- long-term actions
- customer response draft

This separates diagnosis from response generation and creates a more auditable workflow.

---

### 6. Escalation Engine

The Escalation Engine determines whether the AI workflow can continue automatically.

Possible outcomes include:

```text
auto_safe
```

or:

```text
incident_escalation
```

Critical or high-risk incidents can require human approval before operational actions are taken.

---

## 👤 Human-in-the-Loop Safety

High-risk actions are not automatically executed.

For critical incidents, the workflow pauses and presents the operator with explicit choices:

```text
Approve Response
Reject AI Recommendation
Escalate Incident
```

Example:

```text
Decision: incident_escalation
Escalation Team: Incident Response
Approval Required: Yes
Risk Level: Critical
```

This demonstrates a human-in-the-loop pattern suitable for enterprise AI systems where fully autonomous execution may be unsafe.

---

## 🧪 Agent Evaluation

The project includes a labeled support-ticket evaluation dataset.

The evaluation framework independently measures:

- category classification accuracy
- priority classification accuracy
- overall classification accuracy

Current demo evaluation:

| Metric | Result |
|---|---:|
| Tickets Evaluated | 6 |
| Category Accuracy | 100% |
| Priority Accuracy | 100% |
| Overall Accuracy | 100% |

> The included evaluation set contains only six labeled demonstration tickets. These results demonstrate the evaluation pipeline and should not be interpreted as production-level model accuracy.

---

## 🔬 Evaluation-Driven Improvement

An initial evaluation exposed weaker priority classification.

### Baseline

| Metric | Score |
|---|---:|
| Category Accuracy | 100% |
| Priority Accuracy | 50% |
| Overall Accuracy | 75% |

The triage policy and prompt were then refined using explicit operational priority criteria.

### Optimized Policy

| Metric | Score |
|---|---:|
| Category Accuracy | 100% |
| Priority Accuracy | 100% |
| Overall Accuracy | 100% |

This demonstrates an important production AI workflow:

```text
Build → Evaluate → Identify Failure → Improve → Re-evaluate
```

---

## 🧠 Example Scenarios

### Critical Production Incident

Input:

```text
Our production API has been returning 429 errors since this morning.
Thousands of customer requests are failing and our service is
effectively down. We need help immediately.
```

The system identifies:

```text
Category: API
Priority: CRITICAL
Risk: CRITICAL

Probable Cause:
Exceeded API rate limit

SLA:
15-minute response target

Owner:
API Engineering

Decision:
incident_escalation

Human Approval:
Required
```

---

### Low-Risk Feature Request

Input:

```text
It would be useful if the dashboard could export reports
directly to Excel with custom columns.
Is this feature planned?
```

The workflow identifies:

```text
Category: FEATURE_REQUEST
Priority: LOW
Risk: LOW

Owner:
Product

Decision:
auto_safe

Human Approval:
Not required
```

The same architecture therefore supports different operational paths depending on ticket risk and intent.

---

## 🛡️ AI Safety Design

The project intentionally separates probabilistic AI reasoning from deterministic operational controls.

### AI-driven components

- ticket understanding
- classification
- summarization
- investigation reasoning
- resolution generation
- response drafting

### Deterministic controls

- SLA policies
- routing rules
- escalation rules
- approval requirements
- risk thresholds

This architecture prevents the language model from having unrestricted authority over sensitive operational actions.

---

## 🧰 Tech Stack

### AI / Orchestration

- Python
- OpenAI-compatible LLM API
- LangGraph
- LangChain Core
- Pydantic

### Retrieval

- ChromaDB
- Sentence Transformers

### Application

- Streamlit
- Pandas

### API / Backend

- FastAPI

---

## 📁 Project Structure

```text
ai-support-operations-copilot/
│
├── app/
│   ├── agents/
│   │   ├── triage_agent.py
│   │   ├── investigation_agent.py
│   │   └── resolution_agent.py
│   │
│   ├── database/
│   │   └── ticket_store.py
│   │
│   ├── evaluation/
│   │   └── triage_evaluator.py
│   │
│   ├── graph/
│   │
│   ├── models/
│   │
│   ├── rag/
│   │   └── retriever.py
│   │
│   └── tools/
│       ├── sla_engine.py
│       └── escalation_engine.py
│
├── assets/
├── data/
├── main.py
├── streamlit_app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/miliufo/ai-support-operations-copilot.git
cd ai-support-operations-copilot
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file based on:

```bash
cp .env.example .env
```

Add your API credentials to `.env`.

Example:

```env
GROQ_API_KEY=your_api_key_here
```

Never commit the `.env` file or API credentials to Git.

---

## ▶️ Run the Application

Start the Streamlit interface:

```bash
streamlit run streamlit_app.py
```

Then open the local Streamlit URL shown in the terminal.

---

## 🧪 Run Agent Evaluation

The evaluation can be executed directly from the application's:

```text
Agent Evaluation
```

workspace.

The included labeled ticket dataset is used to compare expected classifications with the Triage Agent predictions.

---

## 🎯 What This Project Demonstrates

This project demonstrates practical AI engineering patterns beyond a basic chatbot:

- multi-stage AI workflows
- structured LLM outputs
- agent orchestration
- deterministic business rules
- retrieval-augmented generation
- AI-assisted incident investigation
- confidence-based decision making
- human-in-the-loop controls
- AI evaluation
- prompt iteration
- operational safety boundaries
- enterprise-oriented UI design

---

## ⚠️ Demo Scope

This repository is a portfolio/demo implementation.

Customer records, operational telemetry, support tickets, SLA policies, and knowledge-base content are synthetic demonstration data.

The included evaluation dataset is intentionally small and exists to demonstrate the evaluation architecture rather than claim production-level model performance.

A production deployment would additionally require capabilities such as authentication, persistent storage, observability, audit logging, secret management, larger evaluation datasets, access controls, monitoring, and integration with real support platforms.

---

## 🔮 Future Improvements

Potential production extensions include:

- Zendesk / Intercom integration
- persistent ticket database
- vector-based production knowledge base
- semantic retrieval evaluation
- agent tracing and observability
- automated regression evaluation
- larger labeled evaluation datasets
- confidence calibration
- cost and latency monitoring
- authentication and RBAC
- audit logs
- background incident workflows
- production API deployment
- containerization with Docker

---

## 👨‍💻 Author

Built as an AI Engineering portfolio project demonstrating the design of reliable, evaluated, human-supervised agentic systems.