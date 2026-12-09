"""The shared state that flows through the graph.

Each node receives the full state and returns a *partial dict* of keys to update.
"""

from typing import Literal, TypedDict

from triage.schemas import Category, KBChunk, Urgency


class TicketState(TypedDict, total=False):
    # input
    ticket_id: str
    sender: str
    subject: str
    body: str
    # set by classify
    category: Category
    urgency: Urgency
    # set by retrieve / answer
    kb_hits: list[KBChunk]
    draft_answer: str
    confidence: float
    # set by the final node
    resolution: Literal["auto_replied", "escalated"]
    escalation_summary: str
