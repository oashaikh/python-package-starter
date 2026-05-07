# python-package-starter

A drop-in template for a publishable Python package — `pyproject.toml`,
`src/`-layout, ruff + mypy + pytest, and GitHub Actions for both CI and
trusted PyPI publishing.

## What this repo does

- `src/` layout (the right one — keeps tests from importing source by
  accident).
- `pyproject.toml` with hatchling backend, declarative config, single
  source of truth for ruff / mypy / pytest / coverage.
- A working CLI entrypoint via `[project.scripts]` so `pip install -e .`
  gives you `your-cli` immediately.
- Type hints and `py.typed` marker so downstream packages can `mypy`
  against this one.
- CI matrix: Linux/macOS/Windows × Python 3.11/3.12/3.13.
- Release workflow uses **trusted publishing** (no PyPI API token
  stored in GitHub Secrets — set up the trust on PyPI side).

## Project layout

- `src/your_package/` - actual package source.
  - `core.py` - your code.
  - `cli.py` - argparse-based CLI.
  - `py.typed` - marker file so mypy treats this as typed.
- `tests/` - pytest tests.
- `pyproject.toml` - everything (build, deps, ruff, mypy, pytest).
- `.github/workflows/test.yml` - CI matrix + build smoke.
- `.github/workflows/release.yml` - tag-driven PyPI publish.

## Quick start (renaming for your project)

```bash
# Search-and-replace in your editor:
#   your-package    -> my-cool-thing       (PyPI distribution name)
#   your_package    -> my_cool_thing       (Python import name)
#   your-cli        -> my-cli              (console script name)
#
# Rename the source directory:
git mv src/your_package src/my_cool_thing

# Install in editable mode and test:
pip install -e ".[dev]"
pytest
my-cli --name Ada
```

## Common commands

| Command | Description |
|---|---|
| `make dev` | Install + dev deps. |
| `make test` | Run pytest with coverage. |
| `make lint` | Lint with ruff (check). |
| `make format` | Auto-fix with ruff. |
| `make typecheck` | Run mypy. |
| `make build` | Build sdist + wheel into `dist/`. |

## Publishing to PyPI

This template uses **trusted publishing** (OIDC), so you don't store an
API token in GitHub Secrets:

1. Create the project on PyPI (manually, once).
2. On the PyPI project page → "Publishing" → add a Trusted Publisher with
   your repo + workflow + environment name (`pypi`).
3. Tag a release: `git tag v0.1.0 && git push --tags`.
4. The `release.yml` workflow builds and publishes automatically.

For TestPyPI first runs, swap the publish step to point at TestPyPI and
configure a separate trusted publisher there.

## Why hatchling

`setuptools` works but is more configuration-heavy. `hatchling` is
lighter, ships with PEP 621 native support, and what's used by most modern
Python projects. Switching back to setuptools is a 10-line `pyproject.toml`
change if needed.
