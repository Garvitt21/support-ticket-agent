.PHONY: setup test lint run graph serve-api serve-ui db migrate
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
db:
	docker compose up -d db
migrate:
	uv run python manage.py migrate
serve-api:
	uv run python manage.py runserver 8000
serve-ui:
	cd frontend && npm run dev
