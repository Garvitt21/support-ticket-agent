"""Graph wiring.

            START
              |
          classify
              |  route_after_classify
     +--------+---------+
     |                  |
 retrieve_kb         escalate -> END
     |
   answer
     |  route_after_answer
  +--+------+
  |         |
respond  escalate
  |
 END
"""

from langgraph.graph import END, START, StateGraph

from triage.nodes.answer import answer_from_kb
from triage.nodes.classify import classify_ticket
from triage.nodes.escalate import escalate_to_human
from triage.nodes.respond import respond
from triage.nodes.retrieve import retrieve_kb
from triage.routing import route_after_answer, route_after_classify
from triage.state import TicketState


def build_graph():
    g = StateGraph(TicketState)

    g.add_node("classify", classify_ticket)
    g.add_node("retrieve_kb", retrieve_kb)
    g.add_node("answer", answer_from_kb)
    g.add_node("respond", respond)
    g.add_node("escalate", escalate_to_human)

    g.add_edge(START, "classify")
    g.add_conditional_edges("classify", route_after_classify, ["retrieve_kb", "escalate"])
    g.add_edge("retrieve_kb", "answer")
    g.add_conditional_edges("answer", route_after_answer, ["respond", "escalate"])
    g.add_edge("respond", END)
    g.add_edge("escalate", END)

    return g.compile()
