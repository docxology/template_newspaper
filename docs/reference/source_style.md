# src/ Style

- `from __future__ import annotations`; full type hints; Python 3.10+.
- Dataclasses for the content model; `frozen=True` for value objects (geometry,
  config).
- Strict loaders raise `ValueError` quoting the bad value and the allowed set.
- Small, single-purpose functions; docstrings explain *why*.
- No font name outside `typography.py`; no copy/strings of edition content in
  any module.
- For defensive rendering, try the macOS font candidates first, then Matplotlib's
  packaged STIXGeneral for body faces, then the Base-14 face for the role.
  Missing images use a placeholder.
- Keep `geometry`/`content`/`config` free of ReportLab imports.
