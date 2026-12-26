"""Verify release metadata stays aligned across package, citation, and changelog."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_release_versions_agree() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    version = pyproject["project"]["version"]
    init_text = (ROOT / "src" / "newspaper" / "__init__.py").read_text(encoding="utf-8")
    match = re.search(r'(?m)^__version__\s*=\s*"([^"]+)"', init_text)
    assert match and match.group(1) == version
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    cited = re.search(r'(?m)^version:\s*"([^"]+)"', citation)
    assert cited and cited.group(1) == version
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{version}]" in changelog
