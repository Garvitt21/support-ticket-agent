"""Tiny persistence helpers: auto-replies go to an 'outbox', escalations to a JSONL queue."""

import json
from pathlib import Path

from triage import config


def save_reply(ticket_id: str, reply: str) -> None:
    out = Path(config.OUTBOX_DIR)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{ticket_id}.txt").write_text(reply)


def queue_escalation(record: dict) -> None:
    path = Path(config.ESCALATION_FILE)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        f.write(json.dumps(record) + "\n")
