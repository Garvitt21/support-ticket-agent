# Support Ticket Triage Agent (LangGraph)

Small teams drown in support email. This graph **classifies** each ticket, **answers simple ones from a knowledge base**, and **escalates the rest to a human with a summary**.

```
START -> classify -> [simple?] -> retrieve_kb -> answer -> [confident?] -> respond -> END
                         \                                      \
                          +--------------> escalate <-----------+--> END
```

## Setup

```bash
uv sync                      # installs Python 3.12 + deps
cp .env.example .env         # add your ANTHROPIC_API_KEY
make test                    # foundations pass; exercises fail until you write them
make run                     # triage the sample tickets (CLI)
make db                      # start Postgres (Docker)
make migrate                 # create tables
make serve-api               # Django backend at http://127.0.0.1:8000/api/
cd frontend && npm install   # once
make serve-ui                # React UI at http://localhost:5173
```

## Layout

| Path | What |
|---|---|
| `src/triage/state.py`, `schemas.py` | state + LLM output models (done) |
| `src/triage/graph.py` | graph wiring (done) |
| `config/`, `api/`, `manage.py` | Django backend (done) |
| `frontend/` | React + Vite UI (done) |
| `src/triage/kb.py`, `store.py`, `cli.py` | KB loader, persistence, CLI (done) |
| `src/triage/nodes/classify.py` | **Exercise 1** |
| `src/triage/retrieval.py` | **Exercise 2** |
| `src/triage/nodes/answer.py` | **Exercise 3** |
| `src/triage/routing.py` | **Exercise 4** |
| `src/triage/nodes/escalate.py` | **Exercise 5** |
| `docs/LEARNING.md` | concepts + hints for every exercise |
| `data/kb/` | the knowledge base (markdown, `##` = one chunk) |
