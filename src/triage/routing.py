"""EXERCISE 4: conditional edges. (docs/LEARNING.md -> Exercise 4)

A router is a plain function: state in -> name of the next node out.
"""

from typing import Literal

from triage import config
from triage.schemas import AUTO_CATEGORIES
from triage.state import TicketState


def route_after_classify(state: TicketState) -> Literal["retrieve_kb", "escalate"]:
    """Simple categories (see AUTO_CATEGORIES) -> "retrieve_kb". Everything else -> "escalate".

    Also: urgency == "high" should always escalate, even for simple categories.
    """
    raise NotImplementedError("Exercise 4a: implement route_after_classify")


def route_after_answer(state: TicketState) -> Literal["respond", "escalate"]:
    """If state["confidence"] >= config.CONFIDENCE_THRESHOLD -> "respond", else "escalate"."""
    raise NotImplementedError("Exercise 4b: implement route_after_answer")
