"""Tests for code that is already written (must always pass)."""

from triage.graph import build_graph
from triage.kb import load_kb


def test_kb_loads_and_chunks():
    chunks = load_kb()
    titles = {c.title for c in chunks}
    assert "Refund policy" in titles and "Reset your password" in titles
    assert all(c.text for c in chunks)


def test_graph_compiles():
    assert build_graph() is not None
