.PHONY: setup test lint run graph serve
setup:
	uv sync
test:
	uv run pytest -v
lint:
	uv run ruff check . && uv run ruff format --check .
run:
	uv run triage run data/sample_tickets.json
graph:
	uv run triage graph
serve:
	uv run uvicorn triage.api:app --reload
