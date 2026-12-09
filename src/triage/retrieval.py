"""EXERCISE 2: search the knowledge base. (docs/LEARNING.md -> Exercise 2)"""

from triage.schemas import KBChunk


def search_kb(query: str, chunks: list[KBChunk], k: int = 3) -> list[KBChunk]:
    """Return the top-k chunks most relevant to `query`.

    Start simple, no embeddings needed:
      - lowercase + split query into words, drop tiny stop-words ("the", "a", "my"...)
      - score each chunk = number of query words appearing in (title + text)
        (bonus: weight title matches higher)
      - drop chunks with score 0, sort by score descending, return first k

    Stretch goal: replace with embeddings / BM25 once the tests pass.
    """
    raise NotImplementedError("Exercise 2: implement search_kb")
