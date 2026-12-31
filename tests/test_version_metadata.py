"""Verify release metadata stays aligned across package, citation, and changelog."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_release_versions_agree() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    version = pyproject["project"]["version"]
    init_text = (ROOT / "src" / "newspaper" / "__init__.py").read_text(encoding="utf-8")
    match = re.search(r'(?m)^__version__\s*=\s*"([^"]+)"', init_text)
    assert match and match.group(1) == version
    config = yaml.safe_load((ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
    publication = config["publication"]
    assert publication["intended_version"] == version
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert citation["version"] == version
    for filename in ("codemeta.json", ".zenodo.json"):
        metadata = json.loads((ROOT / filename).read_text(encoding="utf-8"))
        assert metadata["version"] == version, filename
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{version}]" in changelog
    if publication["release_status"] == "unreleased":
        assert "date-released" not in citation
        assert f"## [{version}] - Unreleased" in changelog.splitlines()
        notes = ROOT / "docs/releases" / f"v{version}.md"
        assert notes.read_text(encoding="utf-8").splitlines()[0] == f"# v{version} — Unreleased"


def test_source_cites_the_concept_and_the_archive_has_its_own_doi() -> None:
    config = yaml.safe_load((ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
    publication = config["publication"]
    concept = publication["doi"]
    deposited = publication["version_doi"]
    assert concept and deposited and concept != deposited
    assert publication["version_record"] == f"https://zenodo.org/records/{deposited.rsplit('.', 1)[1]}"
    assert publication["version_record"] in (ROOT / "docs/publishing.md").read_text(encoding="utf-8")

    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    codemeta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
    zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert citation["doi"] == codemeta["identifier"] == concept
    version_of = {
        item["identifier"]
        for item in zenodo["related_identifiers"]
        if item["scheme"] == "doi" and item["relation"] == "isVersionOf"
    }
    assert version_of == {concept}
