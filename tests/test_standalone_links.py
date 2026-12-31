"""References to Template documentation must work outside the monorepo."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = "https://github.com/docxology/template/blob/main/"


def test_upstream_documentation_links() -> None:
    todo = (ROOT / "TODO.md").read_text(encoding="utf-8")
    for target in ("docs/maintenance/platform-4-upgrade.md", "docs/development/public-runtime-matrix.md"):
        assert f"]({TEMPLATE}{target})" in todo

    skill = (ROOT / ".agents/skills/template-newspaper/SKILL.md").read_text(encoding="utf-8")
    assert f"]({TEMPLATE}projects/AGENTS.md#permanent-canonical-exemplars)" in skill


@pytest.mark.parametrize("document", ["TODO.md", ".agents/skills/template-newspaper/SKILL.md"])
def test_all_relative_documentation_links_stay_in_checkout(document: str) -> None:
    page = ROOT / document
    for target in re.findall(r"\]\(\s*<?([^\s)>]+)", page.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        destination = (page.parent / unquote(url.path)).resolve()
        assert destination.is_relative_to(ROOT) and destination.exists(), f"{document} -> {target}"
