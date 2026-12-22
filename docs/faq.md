# FAQ

**Is *The Triplicate* a real paper?**
The masthead pays homage to Crescent City’s *Del Norte Triplicate*.
[Cal Poly Humboldt’s newspaper history](https://www.humboldt.edu/special-collections/northwestern-california-newspapers-del-norte-region) dates
that title’s formation to 1912 and the start of its predecessor, the *Del Norte
Record*, to 1879. The stories and bylines in the specimen are fictional.

**Why a newspaper?**
It is the hardest, most legible test of a layout engine: mastheads, spanning
headlines, flowing columns, rails, boxes, tables and figures, all on one page,
across twelve pages. If the engine can do a newspaper, it can do a report.

**Why ReportLab and not HTML/CSS (WeasyPrint)?**
Pure Python, no system (pango/cairo) dependencies, and exact frame/rule control.
Build the newspaper PDF in the [prepared quickstart environment](quickstart.md#prerequisites).

**Can I make a 4-page or 24-page paper?**
Yes. The `pages:` list in `content/edition.yaml` sets the count; the engine
adapts. The "12-page" figure is just this edition's roster.

**Can I use color?**
The editorial type is monochrome (newsprint) by design, and the halftone scenes
and charts in `figures.py` are grayscale. But the engine fully supports color:
any `figure`/`ad graphic` `path` can point at an RGB PNG (the shipped
`ad_bakery`/`ad_realty`/`ad_grocery`/`ad_festival` graphics are procedural color
examples), the display-ad system (`components.ad_flowables`) is fully color-capable
(background tint, accent, border), and `render.spot_color: true` prints the
nameplate and section labels in a spot color. See `docs/syntax_guide.md` →
"Color & spot color".

**Where does the newspaper PDF come from in the pipeline?**
Stage 02 (analysis), via `scripts/`. Stage 03 separately renders the descriptive
[`docs/manuscript/`](manuscript/README.md). See the [rendering pipeline](rendering_pipeline.md).

**How do I add a new figure type?**
Add a builder to `src/newspaper/figures.py` and register it in `generate_all`;
reference it from a page's `figure: { path: ... }`.

**Why is one page emptier than the others?**
See troubleshooting → under-set. Compact boxes don't fill tall columns; add
prose.
