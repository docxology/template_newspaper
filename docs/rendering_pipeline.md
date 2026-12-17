# Rendering Pipeline

## The newspaper render (Stage 02)

The newspaper PDF is produced by the project's analysis scripts, which the
repository orchestrator runs in lexicographic order during **Stage 02**:

| Script | Does | Output |
|--------|------|--------|
| `00_preflight.py` | imports deps; loads + validates the edition | exit code |
| `10_generate_figures.py` | builds halftone scenes + charts | `output/figures/*.png` |
| `20_render_newspaper.py` | renders 12 pages; writes reports | `output/pdf/the-triplicate.pdf`, `output/data/render_report.json`, `output/reports/render_summary.txt` |

Internally `20_render_newspaper.py` calls `newspaper.engine.build_and_render`,
which: loads `content/` → registers fonts → opens an invariant ReportLab canvas
at the configured trim → renders each page (`layout.render_page`) → saves the PDF
→ returns a [`RenderResult`](api/README.md) with page count, oversets, layout issues,
and a per-page audit.

## The descriptive manuscript (Stage 03)

[`docs/manuscript/`](manuscript/README.md) contains the descriptive paper.
Template Stage 03 renders its reader artifacts and Stage 04 validates them.
The manuscript guide gives the pinned Template revision and project selector.

## The full pipeline

```
Clean → Env Setup → Infra Tests → Project Tests → Analysis(02) → PDF Render(03)
      → Output Validation → Copy Outputs
```

`./run.sh --project templates/template_newspaper --pipeline` runs all of it. The
newspaper is produced at the Analysis stage; the descriptive manuscript at the
PDF Render stage.

## Determinism

The canvas is opened with `invariant=True` and figures are drawn from fixed
procedural recipes (no randomness, no timestamps), so builds with the same inputs, dependencies, and fonts can be compared.
Use the [visual checks](quickstart.md#inspect-it-like-the-engines-authors-do) when
comparing output across environments.
