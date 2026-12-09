from triage import kb
from triage.retrieval import search_kb
from triage.state import TicketState


def retrieve_kb(state: TicketState) -> dict:
    """Find KB chunks relevant to the ticket (uses your search_kb)."""
    query = f"{state['subject']} {state['body']}"
    return {"kb_hits": search_kb(query, kb.load_kb(), k=3)}
