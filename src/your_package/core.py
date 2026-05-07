"""Replace with your package's actual code."""
from __future__ import annotations


def greet(name: str = "world") -> str:
    if not name:
        raise ValueError("name must not be empty")
    return f"hello, {name}"
