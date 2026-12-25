"""Tests for the render stage CLI gate.

A structural ``layout_issue`` makes ``RenderResult.all_pages_fit`` false even
when no flowables were dropped. The CLI must fail closed on both oversets and
layout issues so a pipeline cannot treat an invalid layout as success.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import yaml


def test_preflight_fails_when_matplotlib_is_unavailable(project_root, tmp_path) -> None:
    stub = tmp_path / "stub"
    stub.mkdir()
    (stub / "matplotlib.py").write_text("raise ImportError('matplotlib unavailable')\n", encoding="utf-8")
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(stub), os.environ.get("PYTHONPATH", "")])}
    proc = subprocess.run(
        [sys.executable, str(project_root / "scripts" / "00_preflight.py")],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert proc.returncode == 1
    assert "Missing rendering dependency" in proc.stderr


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


def _write_missing_image_project(root: Path) -> None:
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
                "render": {"output_basename": "missing-image"},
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
                "template": "standard",
                "columns": 2,
                "main": [
                    {
                        "headline": "A story with a missing photo",
                        "body": ["Short copy."],
                        "figure": {"path": "missing/photo.png", "caption": "Missing", "height": 80},
                    }
                ],
            }
        ),
        encoding="utf-8",
    )


def test_render_script_fails_closed_on_missing_images(project_root, tmp_path) -> None:
    _write_missing_image_project(tmp_path)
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
    assert report["missing_images"] == {"1": ["missing/photo.png"]}
    summary = (tmp_path / "output" / "reports" / "render_summary.txt").read_text(encoding="utf-8")
    assert "MISSING IMAGES" in summary
    assert "page 1: missing/photo.png" in summary

    override = subprocess.run(
        [*cmd, "--allow-missing-images", "--allow-overset", "--allow-layout-issues"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert override.returncode == 0, override.stderr
