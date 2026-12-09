from triage.state import TicketState
from triage.store import save_reply


def respond(state: TicketState) -> dict:
    """Send the drafted answer (here: write it to data/outbox/<id>.txt)."""
    save_reply(state["ticket_id"], state["draft_answer"])
    return {"resolution": "auto_replied"}
