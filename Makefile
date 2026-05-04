.PHONY: install test lint typecheck security train serve drift

install:
	pip install -e ".[dev,llm,monitoring,security]"

test:
	pytest

lint:
	ruff check src tests evaluation

typecheck:
	mypy src --ignore-missing-imports

security:
	bandit -r src -c pyproject.toml

train:
	python -m src.models.train --config configs/model_config.yaml

serve:
	uvicorn src.serving.app:app --reload --host 127.0.0.1 --port 8000

drift:
	python -m src.monitoring.drift
