MANAGE := uv run newslytics

.PHONY: help install nltk-data migrate run test lint typecheck audit docs db docker-build clean

help:            ## Show this help
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "%-14s %s\n", $$1, $$2}'

install:         ## Install the project and dev tools into .venv
	uv sync --all-extras

nltk-data:       ## Download NLTK data needed by article.nlp()
	uv run python -m nltk.downloader punkt punkt_tab

migrate:         ## Apply database migrations
	$(MANAGE) migrate

run:             ## Start the development server
	$(MANAGE) runserver

test:            ## Run the test suite with coverage
	uv run pytest --cov --cov-report=term

lint:            ## Run ruff lint and format checks
	uv run ruff check .
	uv run ruff format --check .

typecheck:       ## Run mypy
	uv run mypy

audit:           ## Audit locked dependencies for known vulnerabilities
	uv export -q --locked --all-extras --all-groups --no-emit-project --format requirements-txt > .audit-requirements.txt
	uvx pip-audit --strict --disable-pip -r .audit-requirements.txt; status=$$?; rm -f .audit-requirements.txt; exit $$status

docs:            ## Build the docs into docs/_build/html
	uv run sphinx-build -W -b html docs docs/_build/html

db:              ## Start a local Postgres in Docker
	docker run -d --name newslytics-pg \
		-e POSTGRES_DB=newslytics -e POSTGRES_USER=newslytics \
		-e POSTGRES_PASSWORD=newslytics -p 5432:5432 postgres:17-alpine

docker-build:    ## Build the application image
	docker build -t newslytics .

clean:           ## Remove caches and build artifacts
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .ruff_cache .mypy_cache .pytest_cache .coverage htmlcov dist docs/_build
