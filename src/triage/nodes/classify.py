"""Classify the ticket (category + urgency) using LLM structured output."""

from triage.llm import get_llm
from triage.schemas import Classification
from triage.state import TicketState

CLASSIFY_PROMPT = """You triage customer support tickets. Classify the ticket below.

Categories:
- billing: payments, charges, refunds, invoices, subscriptions
- technical: bugs, errors, performance, browser/API problems, how a feature behaves
- account: login, password, email change, account deletion, profile settings
- general: simple product/pricing/how-to questions that fit none of the above
- complaint: angry or frustrated customers, demands for a manager, threats to leave
- other: sales/enterprise requirements (SSO, compliance, contracts), partnerships, spam,
  or anything that clearly needs a human

Urgency:
- high: service down, data loss, security issue, money lost, or the customer is very angry
- medium: blocked from doing something important but not an emergency
- low: general question, no time pressure

If a ticket fits two categories, pick the one describing the customer's main goal.
If it is not written in English, classify it anyway based on its meaning.

Subject: {subject}
Body: {body}"""


def classify_ticket(state: TicketState) -> dict:
    llm = get_llm().with_structured_output(Classification)
    result = llm.invoke(CLASSIFY_PROMPT.format(subject=state["subject"], body=state["body"]))
    return {"category": result.category, "urgency": result.urgency}
