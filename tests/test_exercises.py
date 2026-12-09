"""Tests for YOUR exercises. They fail (NotImplementedError) until you implement them.

Run one at a time:  uv run pytest tests/test_exercises.py -k search -v
"""

import pytest

from triage.retrieval import search_kb
from triage.routing import route_after_answer, route_after_classify

pytestmark = pytest.mark.exercise


# ---- Exercise 2 ----
def test_search_finds_password_chunk(chunks):
    hits = search_kb("I forgot my password, how do I reset it?", chunks, k=2)
    assert hits[0].title == "Reset your password"


def test_search_respects_k_and_drops_zero_scores(chunks):
    assert len(search_kb("refund charges", chunks, k=1)) == 1
    assert search_kb("zebra spaceship", chunks) == []


# ---- Exercise 4 ----
def test_route_after_classify():
    assert route_after_classify({"category": "billing", "urgency": "low"}) == "retrieve_kb"
    assert route_after_classify({"category": "complaint", "urgency": "low"}) == "escalate"
    assert route_after_classify({"category": "billing", "urgency": "high"}) == "escalate"


def test_route_after_answer():
    assert route_after_answer({"confidence": 0.9}) == "respond"
    assert route_after_answer({"confidence": 0.2}) == "escalate"
    assert route_after_answer({}) == "escalate"  # missing confidence -> be safe
