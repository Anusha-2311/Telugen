.PHONY: install test lint format-check typecheck quality

install:
	python -m pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check .

format-check:
	ruff format --check .

typecheck:
	mypy src

quality: lint format-check test
