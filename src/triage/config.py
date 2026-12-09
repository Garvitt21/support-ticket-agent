"""Central settings, read from environment / .env."""

import os

from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("TRIAGE_MODEL", "claude-haiku-5-5")
CONFIDENCE_THRESHOLD = float(os.getenv("TRIAGE_CONFIDENCE_THRESHOLD", "0.75"))
KB_DIR = os.getenv("TRIAGE_KB_DIR", "data/kb")
OUTBOX_DIR = "data/outbox"
ESCALATION_FILE = "data/escalations.jsonl"
