.DEFAULT_GOAL := help
PYTHON ?= python

.PHONY: help install dev test lint format typecheck build clean

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?##' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}; {printf "  %-12s %s\n", $$1, $$2}'

install:  ## Install package
	$(PYTHON) -m pip install -e .

dev:  ## Install package + dev deps
	$(PYTHON) -m pip install -e ".[dev]"

test:  ## Run tests
	pytest

lint:  ## Lint
	ruff check . && ruff format --check .

format:  ## Auto-fix
	ruff format . && ruff check --fix .

typecheck:  ## Type check
	mypy src

build:  ## Build sdist + wheel
	$(PYTHON) -m build

clean:  ## Remove build artifacts
	rm -rf build dist *.egg-info src/*.egg-info .pytest_cache .ruff_cache .mypy_cache htmlcov .coverage coverage.xml junit.xml report.html
