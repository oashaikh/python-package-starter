"""Tiny CLI entrypoint — wired up via [project.scripts] in pyproject.toml."""
from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from your_package import __version__, greet


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="your-cli", description="example CLI")
    parser.add_argument("--name", default="world", help="who to greet")
    parser.add_argument("--version", action="version", version=__version__)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
