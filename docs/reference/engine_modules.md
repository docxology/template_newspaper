# Engine module map

The local [specimen scripts](scripts.md) call the layout package to build
*The Triplicate* from a data-only edition. The public entry points are
listed in the [API guide](../api/README.md).

| Module | Role |
| --- | --- |
| [`geometry.py`](../../src/newspaper/geometry.py) | Pure page and column geometry, including `ColumnGrid`. |
| [`content.py`](../../src/newspaper/content.py) | Typed edition, page, story, block, box, figure, and ad records, plus YAML loading. |
| [`config.py`](../../src/newspaper/config.py) | Render settings and their validation. |
| [`typography.py`](../../src/newspaper/typography.py) | Font registration and paragraph styles. |
| [`components.py`](../../src/newspaper/components.py) | Flowables for stories, boxes, tables, and figures. |
| [`furniture.py`](../../src/newspaper/furniture.py) | Canvas-drawn nameplates, section banners, folios, rules, and spanning headlines. |
| [`layout.py`](../../src/newspaper/layout.py) | Column frames, content flow, and per-page layout results. |
| [`figures.py`](../../src/newspaper/figures.py) | Halftone illustrations and grayscale charts produced separately from the PDF render. |
| [`engine.py`](../../src/newspaper/engine.py) | Font setup, page rendering, PDF output, and a `RenderResult` for the caller. |

See the [descriptive manuscript](../manuscript/02_engine_architecture.md)
for the rendering design and the [source editing rules](../../src/newspaper/AGENTS.md)
for changes to the engine.
