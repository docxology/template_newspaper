# Style Guide

## Code

- Python 3.10+, `from __future__ import annotations`, full type hints.
- Pure-logic modules (`geometry`, `content`, `config`) import no rendering
  library, so they stay fast and testable.
- Strict loaders: reject unknown keys / invalid enums with a message that quotes
  the offending value *and* the allowed set.
- Only `typography.py` names a font. Everything else uses `Fonts` roles.
- mypy- and ruff-clean. Keep functions small and single-purpose.
- Docstrings explain *why*, not just *what*; match the surrounding density.

## Typography (the paper's look)

- **Regular display** tries Didot, Baskerville, then Hoefler Text before
  `Times-Roman`. Bold tries Didot before `Times-Bold`.
- **Body text** uses Georgia. Each face (regular, bold, italic, bold italic) falls back
  first to its STIXGeneral counterpart from Matplotlib, then to the matching
  Base-14 Times face.
- **Sans labels** use Arial for kickers and folios. Helvetica and
  Helvetica-Bold are the regular and bold fallbacks.
- Headlines never hyphenate (`splitLongWords=0`); body justifies with
  hyphenation on.
- Ink is a near-black gray (newsprint), not pure black; rules are hairlines.
- Hierarchy by size, not by weight alone: lead 44 / primary 23 / secondary 17 /
  minor 12.5 pt.

## Layout conventions

- Tabloid 11×17 default; the bundled edition uses a **4-column** editorial measure
  (~2.4″ on full-width pages, ~1.95″ on the front beside the rail) by pinning
  `columns_default: 4` in `content/edition.yaml`; the engine default when a page/edition
  omits it is 5 (`config.py`). Classifieds run a denser 6-column
  grid; 0.16″ gutters; hairline rules centred in gutters.
- A spanning lead headline is *drawn furniture*; secondary headlines flow at
  single-column width (keep them `secondary`/`minor`).
- Boxes are shaded + ruled; classifieds flow unboxed and dense.
