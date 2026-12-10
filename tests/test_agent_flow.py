"""End-to-end graph tests with a fake LLM (no API key, no network)."""

import pytest

from triage import graph as graph_mod
from triage.nodes import answer, classify, escalate
from triage.schemas import Classification, DraftAnswer


class FakeMsg:
    def __init__(self, content):
        self.content = content


class FakeLLM:
    def __init__(self, classification, draft):
        self.c, self.d, self._schema = classification, draft, None

    def with_structured_output(self, schema):
        clone = FakeLLM(self.c, self.d)
        clone._schema = schema
        return clone

    def invoke(self, prompt):
        if self._schema is Classification:
            return self.c
        if self._schema is DraftAnswer:
            return self.d
        return FakeMsg("- Customer wants: help\n- Why escalated: test")


@pytest.fixture
def run(monkeypatch, tmp_path):
    from triage import config

    monkeypatch.setattr(config, "OUTBOX_DIR", str(tmp_path / "outbox"))
    monkeypatch.setattr(config, "ESCALATION_FILE", str(tmp_path / "esc.jsonl"))

    def _run(category, urgency, confidence, subject, body):
        llm = FakeLLM(
            Classification(category=category, urgency=urgency, reasoning="x"),
            DraftAnswer(answer="Use Forgot password.", confidence=confidence, sources=[]),
        )
        for mod in (classify, answer, escalate):
            monkeypatch.setattr(mod, "get_llm", lambda llm=llm: llm)
        app = graph_mod.build_graph()
        return app.invoke({"ticket_id": "T-x", "sender": "a@b.c", "subject": subject, "body": body})

    return _run


def test_simple_confident_ticket_is_auto_replied(run):
    out = run("account", "low", 0.95, "Reset password", "How do I reset my password?")
    assert out["resolution"] == "auto_replied"
    assert out["draft_answer"]


def test_low_confidence_escalates(run):
    out = run("account", "low", 0.2, "Reset password", "How do I reset my password?")
    assert out["resolution"] == "escalated" and out["escalation_summary"]


def test_complaint_escalates_without_kb(run):
    out = run("complaint", "high", 0.9, "Unacceptable", "Get me a manager")
    assert out["resolution"] == "escalated"
    assert "kb_hits" not in out


def test_no_kb_match_escalates(run):
    out = run("general", "low", 0.9, "zebra", "spaceship zebra")
    assert out["resolution"] == "escalated"
