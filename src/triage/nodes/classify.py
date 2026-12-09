"""EXERCISE 1: classify the ticket. (Read docs/LEARNING.md -> Exercise 1)"""

from triage.llm import get_llm
from triage.schemas import Classification
from triage.state import TicketState


def classify_ticket(state: TicketState) -> dict:
    """Use the LLM with *structured output* to set `category` and `urgency`.

    TODO (you):
      1. llm = get_llm().with_structured_output(Classification)
      2. Build a prompt from state["subject"] and state["body"] that explains each category.
      3. result = llm.invoke(prompt)
      4. Return {"category": result.category, "urgency": result.urgency}
    """
    raise NotImplementedError("Exercise 1: implement classify_ticket")
