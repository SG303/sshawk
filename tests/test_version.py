import tomllib
from pathlib import Path

import sshawk


def test_package_version_matches_pyproject():
    pyproject = Path(__file__).parent.parent / "pyproject.toml"
    project = tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"]
    assert sshawk.__version__ == project["version"]
