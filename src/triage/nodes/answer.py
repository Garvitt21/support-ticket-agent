"""EXERCISE 3: draft a grounded answer + confidence. (docs/LEARNING.md -> Exercise 3)"""

from triage.llm import get_llm
from triage.schemas import DraftAnswer
from triage.state import TicketState


def answer_from_kb(state: TicketState) -> dict:
    """Ask the LLM to answer using ONLY state["kb_hits"], and rate its own confidence.

    TODO (you):
      1. If there are no kb_hits, return {"draft_answer": "", "confidence": 0.0} (no LLM call).
      2. llm = get_llm().with_structured_output(DraftAnswer)
      3. Prompt: include the ticket + the KB excerpts. Tell the model:
         "If the excerpts don't clearly answer the question, give low confidence. Never invent policy."
      4. Return {"draft_answer": result.answer, "confidence": result.confidence}
    """
    raise NotImplementedError("Exercise 3: implement answer_from_kb")
