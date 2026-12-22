# Architecture

## The core idea: drawn furniture, flowed body

A newspaper page has two kinds of element:

1. **Furniture** — fixed elements at known coordinates: the nameplate, the
   section banner, the folio, the hairline rules between columns, and the
   spanning lead headline. These are *drawn* on the canvas.
2. **Body** — the prose, which must wrap and *flow* down one column and into the
   next, moving whole flowables in order.

The engine draws the furniture first. Crucially, the furniture functions
**return the y-coordinate at which the column grid may begin**, so the flowed
body always clears the masthead/headline above it. Then the body flows through
ReportLab `Frame`s via `Frame.addFromList`. If the next flowable does not fit
its current frame, it is offered whole to the next frame. Component builders
keep headings with opening content, and the renderer reports any flowables
left after the final frame as overset. Drawing furniture before flowing copy
lets a spanning headline sit above the columns it spans.

```
            ┌───────────────────────── content box ─────────────────────────┐
 furniture  │  N A M E P L A T E   (drawn)            folio line (drawn)     │
   (drawn)  │  ───────────────────────────────────────────────────────────  │
            │  KICKER / SPANNING LEAD HEADLINE / deck  (drawn → returns y₀)   │
 body grid  │ rail │ col1   │ col2   │ col3   │ col4   │   ← frames start y₀  │
  (flowed)  │ idx  │ flows… │ flows… │ flows… │ flows… │                      │
            │ wx   │        │        │        │        │                      │
            │      │  folio rule (drawn)                                      │
            └────────────────────────────────────────────────────────────────┘
```

## Module map

| Module | Responsibility | Imports ReportLab? |
|--------|----------------|:--:|
| `geometry` | page trim, margins, `ColumnGrid` math | no |
| `typography` | font registration, paragraph stylesheet | yes |
| `content` | typed model and edition loading | no |
| `config` | render settings, defaults, and validation | yes, for spot color |
| `figures` | halftone scenes (Pillow) + charts (Matplotlib) | no |
| `components` | flowables: story, drop cap, box, table, pull quote, figure | yes |
| `furniture` | canvas drawing: nameplate, band, folio, rules, lead | yes |
| `layout` | frame construction + content flow per page | yes |
| `engine` | render the whole edition → PDF + report | yes |

## Render configuration

`NewspaperConfig.from_dict()` uses defaults when `render` is omitted or
evaluates false. Otherwise it requires a mapping and rejects unknown keys.
It also rejects unknown page sizes, column counts below
one, negative gutters, nonpositive rail widths, and an empty output basename.

Use YAML booleans for `draft_grid` and `spot_color`; the current loader
uses truthiness, so a quoted `"false"` is treated as true. If spot color
is enabled and `spot_hex` cannot be parsed, the renderer omits spot color.
Stricter handling of these values is tracked in the
[backlog](TODO.md).

## The rail

When a page sets `rail_enabled`, the leftmost area becomes a fixed-width rail
(`config.rail_inches`, default 1.55″) drawn independently of the main grid, so
the main columns keep a readable ~1.95″ measure (4 main columns beside the
rail; full-width editorial pages run 4 columns at ~2.4″). The rail gets its own flowable
list (index, weather, refers); the main well gets the lead body and the rest.
`page.columns` counts **main** columns; the rail is extra.

## Flow and over-set

`layout._flow` walks the frames, calling `addFromList` on each until content is
exhausted. Anything left over after the last frame is counted as **over-set** —
copy that did not fit. `RenderResult.oversets` reports it per page;
`all_pages_fit` is the single boolean a caller checks. Over-set is a failure, not
a warning: it means a reader would lose copy.

## Why ReportLab

ReportLab gives the native engine explicit control over frames and vector
rules. The standalone build uses the prepared Python 3.14 or 3.15 environment
and matching Template SDK described in the [quickstart prerequisites](quickstart.md#prerequisites).
It uses PyYAML to read the edition, ReportLab to write PDF, and Pillow and
Matplotlib to generate the specimen's figures. The descriptive manuscript
uses a separate [pinned renderer](manuscript/README.md).

The engine tries installed faces first and uses ReportLab's base-14 fallbacks
when those faces are unavailable. Font metrics can change line fitting,
column placement, and whether a page is overset. Run the
[native checks](quickstart.md#run-the-native-checks) and inspect the page rasters
in the intended environment before relying on a layout.
