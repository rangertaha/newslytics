# Contributing

Bug reports and pull requests are welcome.

## Development

You need [uv](https://docs.astral.sh/uv/) and a PostgreSQL server (`make db`
starts one in Docker). Install the project and dev tools into `.venv`:

```sh
uv sync --all-extras
```

Run the same checks CI runs before opening a pull request:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run newslytics makemigrations --check --dry-run
uv run pytest --cov
uv run sphinx-build -W -b html docs docs/_build/html
```

## Pull requests

Keep a pull request to one change, add a test for any bug it fixes, and add a
line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.
