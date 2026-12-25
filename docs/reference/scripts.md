# scripts/

Thin Stage-02 orchestrators, run by the pipeline in lexicographic order. Each
wires engine functions to the filesystem; all logic lives in `src/newspaper/`.

| Script | Role |
|--------|------|
| `_bootstrap.py` | shared path/logging helper (repo-root discovery + logger fallback) |
| `00_preflight.py` | confirm deps import and the edition loads/validates |
| `10_generate_figures.py` | write halftone scenes + charts to `output/figures/` |
| `20_render_newspaper.py` | render the 12-page PDF + write render report/summary |

Run these commands from the repository root after activating the environment prepared in the [quickstart](../quickstart.md).

```bash
python scripts/00_preflight.py
python scripts/10_generate_figures.py
python scripts/20_render_newspaper.py
```

The renderer exits nonzero on overset, structural layout issues, or missing and
unreadable images by default. `--allow-overset`, `--allow-layout-issues`, and
`--allow-missing-images` downgrade each to a warning.

See the [build guide](../quickstart.md) for standalone setup, and the [manuscript guide](../manuscript/README.md)
for using the Template renderer.
