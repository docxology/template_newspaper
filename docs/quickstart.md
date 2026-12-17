# Quickstart

## Prerequisites

For a standalone checkout, follow the genuine SDK/dev setup in
[`README.md`](../README.md#quick-start), then activate that project's environment.
The standalone SDK requirement is `research-project-template==5.2.0`. Build
it from the [recorded export source](https://github.com/docxology/template/commit/5f6566160ed5787b91a20fab984d31ce1366a8ee)
when a released wheel is unavailable. The separate manuscript renderer uses
its own pin. The native environment provides `reportlab`, `Pillow`,
`matplotlib`, and PyYAML. In the monorepo,
enter `projects/templates/template_newspaper/` first and select its prepared
environment. No external PDF compiler is needed for the newspaper itself;
`pdftoppm` is a separate visual-review prerequisite.

## Build the specimen edition

Run from the project directory (already the repository root in a standalone clone):

```bash
python scripts/00_preflight.py
python scripts/10_generate_figures.py      # figures → output/figures/
python scripts/20_render_newspaper.py      # 12-page PDF → output/pdf/the-triplicate.pdf
open output/pdf/the-triplicate.pdf
```

Once the edition's figures are available, the [Python API](api/README.md) can render the PDF:

```python
from pathlib import Path
from newspaper.engine import build_and_render
r = build_and_render(Path("."))           # run from the project dir
print(r.page_count, r.all_pages_fit)      # 12 True
```

## Inspect it like the engine's authors do

```bash
pdfinfo output/pdf/the-triplicate.pdf | grep -E 'Pages|Page size'
pdftoppm -png -r 100 output/pdf/the-triplicate.pdf /tmp/triplicate
open /tmp/triplicate-01.png
```

## Run via the repository orchestrator

```bash
# From the monorepo root only; this script is not shipped at a standalone root
./run.sh --project templates/template_newspaper --pipeline
```

Stage 02 runs the `scripts/` (figures + newspaper render); Stage 03 renders the
descriptive manuscript. See the [manuscript guide](manuscript/README.md) for an exact standalone source snapshot.

## Run the native checks

```bash
python -I -m pytest tests/ --cov=src --cov-fail-under=90
```

Run `mypy src/newspaper` and `ruff check src scripts tests` with the monorepo
toolchain or separately prepared tools. The `dev` extra supplies the test tools.
Inspect the rasterized pages separately for visual acceptance.
