# Support Ticket Triage Agent (LangGraph)

Small teams drown in support email. This agent **classifies** each ticket, **answers simple ones from a knowledge base**, and **escalates the rest to a human with a summary**.

```
ticket -> classify -> [simple & not urgent?] -> retrieve_kb -> answer -> [confident?] -> auto-reply
                              \                                              \
                               +-----------------> escalate (human) <---------+
```

Escalation happens when the category is complex (complaint/other), urgency is high, the KB has no match, or answer confidence is below `TRIAGE_CONFIDENCE_THRESHOLD` (default 0.75).

## Stack

| Layer | Tech |
|---|---|
| Agent | LangGraph + Claude (`langchain-anthropic`), Pydantic structured output |
| Backend | Django (plain JSON views) |
| Database | PostgreSQL 16 (Docker Compose, host port 5433) |
| Frontend | React + Vite |
| Tooling | uv, pytest, ruff, GitHub Actions |

## Setup

Requirements: [uv](https://docs.astral.sh/uv/), Node 20+, Docker.

```bash
uv sync                          # Python 3.12 + dependencies
cp .env.example .env             # then set ANTHROPIC_API_KEY
make db                          # start Postgres in Docker
make migrate                     # create tables
(cd frontend && npm install)     # once
```

## Run

```bash
make serve-api    # Django API  -> http://127.0.0.1:8000/api/
make serve-ui     # React UI    -> http://localhost:5173
make run          # CLI: triage the sample tickets in data/sample_tickets.json
make test         # tests (fake LLM, no API key needed)
```

Without `ANTHROPIC_API_KEY` the UI and database work, but triaging a ticket fails because classification, answering and summarizing call Claude.

Inspect the data with any Postgres client (TablePlus, DBeaver, pgAdmin): host `127.0.0.1`, port `5433`, db/user/password `triage`, table `api_ticket`.

## API

| Method | Path | Purpose |
|---|---|---|
| POST | `/api/tickets` | `{sender, subject, body}` -> run the graph, save the result |
| GET | `/api/escalations` | tickets escalated to a human, newest first |
| GET | `/api/health` | health check |

## Layout

| Path | What |
|---|---|
| `src/triage/graph.py` | graph wiring |
| `src/triage/nodes/` | classify, retrieve, answer, respond, escalate |
| `src/triage/routing.py` | conditional edges (classify and confidence routing) |
| `src/triage/retrieval.py` | keyword search over the KB |
| `src/triage/schemas.py`, `state.py` | LLM output models and graph state |
| `config/`, `api/`, `manage.py` | Django project, `Ticket` model, views |
| `frontend/` | React app |
| `data/kb/` | knowledge base (markdown, each `##` section is one chunk) |
| `docs/LEARNING.md` | concepts behind each part of the agent |
| `tests/` | foundation, routing/search and end-to-end graph tests |

## Next ideas

Human-in-the-loop approval with `interrupt()` and a checkpointer, embeddings retrieval, an eval set to measure classification accuracy, LangSmith tracing, and a real inbox integration (Gmail or webhook).
