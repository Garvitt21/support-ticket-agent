"""Keyword search over the knowledge base."""

import re

from triage.schemas import KBChunk

STOP_WORDS = {
    "a",
    "an",
    "the",
    "i",
    "me",
    "my",
    "we",
    "our",
    "you",
    "your",
    "is",
    "are",
    "was",
    "were",
    "be",
    "been",
    "do",
    "does",
    "did",
    "can",
    "could",
    "would",
    "should",
    "how",
    "what",
    "why",
    "when",
    "where",
    "to",
    "of",
    "in",
    "on",
    "for",
    "and",
    "or",
    "it",
    "this",
    "that",
    "with",
    "at",
    "by",
    "from",
    "as",
    "not",
    "have",
    "has",
    "had",
    "but",
    "if",
    "so",
    "am",
    "im",
}


def _tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"\w+", text.lower()) if w not in STOP_WORDS and len(w) > 1}


def search_kb(query: str, chunks: list[KBChunk], k: int = 3) -> list[KBChunk]:
    """Return the top-k chunks by keyword overlap (title matches count double)."""
    q = _tokens(query)
    scored = []
    for chunk in chunks:
        score = len(q & _tokens(chunk.text)) + 2 * len(q & _tokens(chunk.title))
        if score > 0:
            scored.append((score, chunk))
    scored.sort(key=lambda pair: pair[0], reverse=True)  # stable: ties keep KB order
    return [chunk for _, chunk in scored[:k]]
