import tomllib
from pathlib import Path

import pytest

from tollbooth.cli import main


def test_version_matches_pyproject(capsys: pytest.CaptureFixture[str]) -> None:
    pyproject = tomllib.loads((Path(__file__).parents[1] / "pyproject.toml").read_text())
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out == f"tollbooth {pyproject['project']['version']}\n"
