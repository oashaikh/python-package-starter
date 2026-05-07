from __future__ import annotations

import pytest

from your_package.cli import main


def test_cli_default(capsys: pytest.CaptureFixture[str]) -> None:
    rc = main([])
    out = capsys.readouterr().out.strip()
    assert rc == 0
    assert out == "hello, world"


def test_cli_named(capsys: pytest.CaptureFixture[str]) -> None:
    rc = main(["--name", "Ada"])
    assert rc == 0
    assert capsys.readouterr().out.strip() == "hello, Ada"


def test_cli_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert "0.1.0" in capsys.readouterr().out
