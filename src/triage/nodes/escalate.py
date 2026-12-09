"""EXERCISE 5: summarize for a human and queue the escalation. (docs/LEARNING.md -> Exercise 5)"""

from triage.llm import get_llm  # noqa: F401  (you'll use this)
from triage.state import TicketState
from triage.store import queue_escalation  # noqa: F401  (you'll use this)


def escalate_to_human(state: TicketState) -> dict:
    """Write a short handoff summary a busy human can read in 10 seconds, then queue it.

    TODO (you):
      1. Ask the LLM (plain llm.invoke, no structured output needed) for a summary with:
         what the customer wants, what's been tried/drafted, why it was escalated, suggested next step.
         Pass in category, urgency, the ticket text, and draft_answer/kb_hits if present.
      2. queue_escalation({...ticket_id, subject, category, urgency, summary...})
      3. Return {"resolution": "escalated", "escalation_summary": summary_text}

    Tip: result.content is the text of an AIMessage.
    """
    raise NotImplementedError("Exercise 5: implement escalate_to_human")
