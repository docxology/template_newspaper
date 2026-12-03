# scripts/

Thin Stage-02 orchestrators, run by the pipeline in lexicographic order. Each
wires engine functions to the filesystem; all logic lives in `src/newspaper/`.

| Script | Role |
|--------|------|
| `_bootstrap.py` | shared path/logging helper (repo-root discovery + logger fallback) |
| `00_preflight.py` | confirm deps import and the edition loads/validates |
| `10_generate_figures.py` | write halftone scenes + charts to `output/figures/` |
| `20_render_newspaper.py` | render the 12-page PDF + write render report/summary |

Run these commands from the repository root after the locked setup in the quickstart.

```bash
uv run --no-sync python scripts/00_preflight.py
uv run --no-sync python scripts/10_generate_figures.py
uv run --no-sync python scripts/20_render_newspaper.py
```

The renderer exits nonzero on overset by default. The `--allow-overset`
option reports overset as a warning.

See the [build guide](../quickstart.md) for locked standalone setup and
registration in the pinned Template checkout.
