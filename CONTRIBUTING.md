# Contributing

## Development setup

Install Python 3.14+ and [uv](https://docs.astral.sh/uv/), then run:

```bash
uv sync --locked
uv run psolver list
```

## Quality checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv build
```

Use `uv run ruff format .` to format changes. When changing dependencies,
run `uv lock` and commit both `pyproject.toml` and `uv.lock`.

## Adding a solver

1. Add a module under `src/psolver/labs/<category>/`.
2. Implement a class accepting a target URL and a `run() -> bool` method.
3. Return `True` only when the lab's explicit success condition is detected.
4. Register the class in `SOLVERS` and its description in `list_solvers()` in
   `src/psolver/cli.py`.
5. Add offline tests for request framing and success/failure behavior.
6. Document the solver and link its public lab description.

Tests must use mocks or local fixtures rather than external lab targets.
Preserve deliberate HTTP framing: malformed requests may be essential to a lab.

## Pull requests

Keep changes focused, explain the motivation and verification, and update relevant
documentation. Never include credentials, session cookies, or live lab identifiers
in committed fixtures or logs.
