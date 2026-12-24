"""Tests for the render stage CLI gate.

A structural ``layout_issue`` makes ``RenderResult.all_pages_fit`` false even
when no flowables were dropped. The CLI must fail closed on both oversets and
layout issues so a pipeline cannot treat an invalid layout as success.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import yaml


def _write_layout_issue_project(root: Path) -> None:
    content = root / "content"
    pages = content / "pages"
    pages.mkdir(parents=True, exist_ok=True)

    (content / "edition.yaml").write_text(
        yaml.safe_dump(
            {
                "masthead": {
                    "nameplate": "The Triplicate",
                    "city": "Crescent City",
                    "state": "California",
                    "date": "Wednesday, May 27, 2026",
                },
                "render": {"output_basename": "layout-issue"},
                "pages": ["00_front.yaml"],
            }
        ),
        encoding="utf-8",
    )
    (pages / "00_front.yaml").write_text(
        yaml.safe_dump(
            {
                "number": 1,
                "section": "A",
                "department": "Front Page",
                "template": "front",
                "columns": 2,
                "lead": {
                    # Long enough that the manually drawn lead pushes the column
                    # well above the body bottom, producing a real layout issue.
                    "headline": " ".join(["Extraordinary"] * 300),
                    "body": ["A single body paragraph."],
                },
                "main": [],
            }
        ),
        encoding="utf-8",
    )


def test_render_script_fails_closed_on_layout_issues(project_root, tmp_path) -> None:
    _write_layout_issue_project(tmp_path)
    cmd = [
        sys.executable,
        str(project_root / "scripts" / "20_render_newspaper.py"),
        "--project-root",
        str(tmp_path),
    ]

    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    assert proc.returncode == 1, proc.stderr
    report = json.loads((tmp_path / "output" / "data" / "render_report.json").read_text(encoding="utf-8"))
    assert report["all_pages_fit"] is False
    summary = (tmp_path / "output" / "reports" / "render_summary.txt").read_text(encoding="utf-8")
    assert "LAYOUT ISSUES" in summary
    assert "page 1: column well has non-positive height" in summary

    override = subprocess.run(
        [*cmd, "--allow-layout-issues", "--allow-overset"], capture_output=True, text=True, check=False
    )
    assert override.returncode == 0, override.stderr
