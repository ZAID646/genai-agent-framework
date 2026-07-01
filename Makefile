.PHONY: install dev test run lint

install:
	pip install -e .

dev:
	pip install -e ".[dev]"

test:
	pytest tests/ -v

run:
	uvicorn src.app.main:app --reload --host 0.0.0.0 --port 8000

run-cli:
	python -m src.app.cli

lint:
	ruff check src/ tests/
