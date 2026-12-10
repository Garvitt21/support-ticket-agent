"""Summarize a ticket for a human and queue the escalation."""

from triage.llm import get_llm
from triage.state import TicketState
from triage.store import queue_escalation

ESCALATE_PROMPT = """Write a handoff note for a busy support agent who will read it in 10 seconds.
Use exactly these 4 short bullet points:
- Customer wants: ...
- Context: (category, urgency, what the system tried or drafted, if anything)
- Why escalated: ...
- Suggested next step: ...

Category: {category}
Urgency: {urgency}
Sender: {sender}
Subject: {subject}
Body: {body}
{draft}"""


def escalate_to_human(state: TicketState) -> dict:
    draft = ""
    if state.get("draft_answer"):
        draft = (
            f"\nDraft reply the system wrote (confidence {state.get('confidence', 0):.2f}, "
            f"too low to send):\n{state['draft_answer']}"
        )
    elif state.get("kb_hits") is not None and state.get("category") in (
        "billing",
        "technical",
        "account",
        "general",
    ):
        draft = "\nThe knowledge base had no relevant answer."

    prompt = ESCALATE_PROMPT.format(
        category=state.get("category", "unknown"),
        urgency=state.get("urgency", "unknown"),
        sender=state.get("sender", "unknown"),
        subject=state["subject"],
        body=state["body"],
        draft=draft,
    )
    summary = get_llm().invoke(prompt).content
    if not isinstance(summary, str):  # content can be a list of blocks
        summary = "".join(b.get("text", "") for b in summary if isinstance(b, dict))

    queue_escalation(
        {
            "ticket_id": state["ticket_id"],
            "subject": state["subject"],
            "category": state.get("category"),
            "urgency": state.get("urgency"),
            "summary": summary,
        }
    )
    return {"resolution": "escalated", "escalation_summary": summary}
