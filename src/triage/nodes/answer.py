"""Draft an answer grounded in the retrieved KB chunks, with a confidence score."""

from triage.llm import get_llm
from triage.schemas import DraftAnswer
from triage.state import TicketState

ANSWER_PROMPT = """You are a customer support agent. Answer the customer's ticket using ONLY the
knowledge base excerpts below.

Rules:
- Never invent policies, prices, features, or timelines that are not in the excerpts.
- If the excerpts do not clearly answer the question, give a LOW confidence (below 0.5).
- If they fully answer it, give a HIGH confidence (above 0.8).
- Be concise, friendly, and address the customer's actual question.

Knowledge base excerpts:
{context}

Ticket subject: {subject}
Ticket body: {body}"""


def answer_from_kb(state: TicketState) -> dict:
    hits = state.get("kb_hits") or []
    if not hits:
        return {"draft_answer": "", "confidence": 0.0}

    context = "\n\n".join(f"### {c.title}\n{c.text}" for c in hits)
    llm = get_llm().with_structured_output(DraftAnswer)
    result = llm.invoke(
        ANSWER_PROMPT.format(context=context, subject=state["subject"], body=state["body"])
    )
    return {"draft_answer": result.answer, "confidence": result.confidence}
