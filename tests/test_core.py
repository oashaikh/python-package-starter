from __future__ import annotations

import pytest

from your_package import greet


def test_greet_default() -> None:
    assert greet() == "hello, world"


def test_greet_named() -> None:
    assert greet("Ada") == "hello, Ada"


def test_greet_empty_raises() -> None:
    with pytest.raises(ValueError, match="must not be empty"):
        greet("")
