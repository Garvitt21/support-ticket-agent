# Learning guide: concepts behind each part of the agent

> All five parts below are now implemented. Read each section, then open the matching file to see how it works, or delete the body of a function and re-implement it as practice.

Work in order. After each one, run its test / the CLI and commit.
Docs: https://langchain-ai.github.io/langgraph/ · https://python.langchain.com/docs/

---
## 0. The mental model (read first, 10 min)

LangGraph = a **state machine for LLM apps**.

| Concept | Meaning | Where in this repo |
|---|---|---|
| **State** | A shared dict (`TypedDict`) passed through the graph | `state.py` |
| **Node** | A function `state -> partial dict`. LangGraph merges the returned keys into state | `nodes/*.py` |
| **Edge** | "after A, go to B" | `graph.py` |
| **Conditional edge** | A *router function* returns the next node's name | `routing.py` |
| **compile()** | Turns the builder into a runnable app: `app.invoke(state)` | `graph.py` |

Key rule: nodes **return only what they change**. Returning `{"category": "billing"}` updates one key; the rest stays.

Try: `uv run triage graph` and paste the Mermaid output into https://mermaid.live to see the graph.

---
## Exercise 1: `classify_ticket` (nodes/classify.py)

**Concepts**
- **Structured output**: `llm.with_structured_output(MyPydanticModel)` makes the model return a validated object instead of free text. `result.category` just works. No JSON parsing.
- **Prompting for classification**: define each category in the prompt with a one-line description and examples. Vague labels = inconsistent results.
- Why `temperature=0` (see `llm.py`).

**Check yourself**: what happens if the ticket is in another language? What if it fits two categories? (Add a rule to your prompt.)

**Test**: needs an API key. `cp .env.example .env`, add key, then run a quick script calling `classify_ticket({"subject": "...", "body": "..."})`.

---
## Exercise 2: `search_kb` (retrieval.py)

**Concepts**
- **Retrieval**: the "R" in RAG. Find relevant text first, then let the LLM answer from it. This prevents hallucination.
- **Tokenizing**: `re.findall(r"\w+", text.lower())`.
- **Stop-words**: words like "the/my/how" match everything, so ignore them.
- **Scoring + top-k**: `sorted(..., key=..., reverse=True)[:k]`.

**Test**: `uv run pytest tests/test_exercises.py -k search -v`

**Stretch**: BM25 (`rank_bm25` package) or embeddings (`langchain` embeddings + a vector store). Note when keyword search fails (synonyms: "money back" vs "refund").

---
## Exercise 3: `answer_from_kb` (nodes/answer.py)

**Concepts**
- **Grounded generation**: put KB excerpts in the prompt and forbid outside knowledge.
- **Self-reported confidence**: ask the model for a 0-1 score. It is imperfect but useful as a gate. (Discuss: why is this unreliable? How could you improve it, e.g. by checking whether `kb_hits` is empty first?)
- **Early return**: handle the no-hits case *without* calling the LLM (cheaper, safer).
- Formatting context: `"\n\n".join(f"### {c.title}\n{c.text}" for c in hits)`.

**Check yourself**: try a ticket the KB can't answer (T-004 in sample tickets). Is the confidence low?

---
## Exercise 4: routers (routing.py)

**Concepts**
- A **conditional edge** calls your function with the state and uses the returned string as the next node. Return type `Literal[...]` documents the options and matches the list in `graph.py`.
- Use `state.get("key", default)` because `TypedDict(total=False)` keys may be missing.
- **Fail safe**: when unsure, escalate. A wrongly-escalated ticket costs a human 1 minute; a wrong auto-reply costs a customer.

**Test**: `uv run pytest tests/test_exercises.py -k route -v` (no API key needed).

---
## Exercise 5: `escalate_to_human` (nodes/escalate.py)

**Concepts**
- **Summarization prompt design**: specify the output shape (3-4 bullets) and audience ("a busy support agent").
- Plain `llm.invoke(str)` returns an `AIMessage`; text is `.content`.
- **Side effects in nodes**: `queue_escalation` writes to a JSONL file. In production this would be Slack / Zendesk / email. Keep side effects at the edges of the graph.

---
## Run everything end to end

```bash
uv run triage run data/sample_tickets.json
cat data/escalations.jsonl ; ls data/outbox
```
Expected: T-001 and T-002 auto-reply; T-003 and T-004 escalate.

---
## Next-level ideas (after the basics)

1. **Human-in-the-loop** with `interrupt()` + a checkpointer (`MemorySaver`), so a human approves drafts before sending.
2. **Evals**: a labelled set of tickets and a script measuring classification accuracy / escalation precision.
3. **Embeddings retrieval** with a vector store.
4. **LangSmith tracing** (set `LANGSMITH_API_KEY`, `LANGSMITH_TRACING=true`) to see every node's input and output.
5. **Real inbox integration**: Gmail API or a webhook (Django) instead of a JSON file.
6. **Retry/fallback node** when the LLM output fails validation.
