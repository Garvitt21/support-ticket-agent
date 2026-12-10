"""Conditional edges: plain functions mapping state -> name of the next node."""

from typing import Literal

from triage import config
from triage.schemas import AUTO_CATEGORIES
from triage.state import TicketState


def route_after_classify(state: TicketState) -> Literal["retrieve_kb", "escalate"]:
    """Simple, non-urgent categories go to the KB; everything else to a human."""
    if state.get("urgency") == "high":
        return "escalate"
    if state.get("category") in AUTO_CATEGORIES:
        return "retrieve_kb"
    return "escalate"


def route_after_answer(state: TicketState) -> Literal["respond", "escalate"]:
    """Reply automatically only when confident. Missing confidence means escalate."""
    if state.get("confidence", 0.0) >= config.CONFIDENCE_THRESHOLD:
        return "respond"
    return "escalate"
