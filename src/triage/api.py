"""Backend: FastAPI wrapping the graph. Also serves the frontend at /.

Run:  uv run uvicorn triage.api:app --reload      then open http://127.0.0.1:8000
"""

import json
import uuid
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from triage import config
from triage.graph import build_graph

app = FastAPI(title="Support Ticket Triage Agent")
graph = build_graph()
STATIC = Path(__file__).parent / "static"


class TicketIn(BaseModel):
    sender: str = "customer@example.com"
    subject: str
    body: str


@app.get("/api/health")
def health():
    return {"ok": True}


@app.post("/api/tickets")
def submit_ticket(t: TicketIn):
    """Run one ticket through the graph and return the outcome."""
    state = {"ticket_id": f"T-{uuid.uuid4().hex[:6]}", **t.model_dump()}
    out = graph.invoke(state)
    return {
        "ticket_id": out["ticket_id"],
        "category": out.get("category"),
        "urgency": out.get("urgency"),
        "confidence": out.get("confidence"),
        "resolution": out.get("resolution"),
        "reply": out.get("draft_answer") if out.get("resolution") == "auto_replied" else None,
        "escalation_summary": out.get("escalation_summary"),
    }


@app.get("/api/escalations")
def list_escalations():
    """The human queue: everything the agent escalated."""
    path = Path(config.ESCALATION_FILE)
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
