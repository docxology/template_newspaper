# Engine Architecture

The engine is nine small modules, each with one responsibility.

`geometry` is pure arithmetic over points: the page trim, its margins, and a
`ColumnGrid` that partitions a region into equal columns with gutters and
reports the centre of each gutter (where a hairline rule is drawn). It imports
no rendering library, which makes the column mathematics trivially testable.

`content` defines the typed object graph — `Edition`, `Page`, `Story`, `Box`,
`Figure`, `Block` — and the YAML loaders that build it. A body element may be a
bare string or a tagged mapping. Unknown page templates and box kinds raise
errors that name the offending value and the allowed set.

`config` handles render settings such as trim size, column count, rail width
and gutter. Omitted or false-valued `render` sections use defaults. A truthy
section must be a mapping, unknown keys raise errors, and the constructor checks
supported sizes and basic bounds. The loader uses Python truthiness for
`draft_grid` and `spot_color`, so a quoted `"false"` is truthy. When spot color
is enabled and `spot_hex` cannot be parsed, the renderer omits spot color. The
[architecture guide](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/docs/architecture.md)
records the current contract and points to the validation backlog.

`typography` resolves installed faces into named `Fonts` roles and builds the
paragraph stylesheet. Display regular tries Didot, Baskerville and Hoefler
Text in order, then Times-Roman. Display bold tries Didot Bold, then
Times-Bold. The four body roles try the matching Georgia faces before the
corresponding Times faces. Sans labels try Arial or Arial Bold for their
respective roles, then Helvetica or Helvetica-Bold. The
[source style guide](https://github.com/docxology/template_newspaper/blob/main/docs/reference/source_style.md)
maintains the per-role registration order.

`figures` is the only module that *generates* imagery: the halftone harbour,
lighthouse and redwood engravings (Pillow), the weather, tide and crab-landings
charts (Matplotlib), and the colour display-ad graphics. It writes the PNGs
that `components` later places.

`components` builds the flowables that live *inside* a column: a story’s
headline, byline and body; a raised drop cap; a pull quote; a ruled box; a data
table; a figure with its cutline. `furniture` draws the elements that are
*placed* rather than flowed: the nameplate and its ears, the section banner, the
folio, the hairline column rules, and the spanning lead headline.

`layout` is the bridge. For each page it draws the furniture (which returns the
y-coordinate where the column grid begins), constructs the column frames —
including an optional narrow rail and the room reserved for a spanning headline
— and pours whole flowables into the frames with ReportLab’s `Frame.addFromList`
without paragraph splitting. If a story has an inline heading and a body,
the builder puts the introductory flowables and first body flowable in one
row so they can move together. The renderer counts flowables left after
placement and records the count by page as overset in the render report.

`engine` ties it together: register fonts, build the stylesheet, open a canvas
at the configured trim, render each page, and write the PDF plus a
machine-readable render report.

This **drawn-furniture / flowed-body** split is the key architectural choice. A
pure document-template approach cannot place a headline that spans several
columns above body text that flows beneath it; drawing the furniture first, and
beginning the column frames below it, makes spanning headlines, standing boxes
and automatic text flow coexist on the same page.

## Methods

The native pipeline follows four steps:

1. **Load** — `content` parses `edition.yaml` and the page files it lists into
   the typed `Edition` graph, following manifest order.
2. **Measure** — `geometry` supplies the trim and column arithmetic. The layout
   combines the trim and margins with the configured gutter and resolved
   column count to construct the frames.
3. **Compose** — `components` and `furniture` build the flowed and drawn
   elements; `layout` pours them into the column frames and reports any content
   that does not fit as an over-set page rather than dropping it silently.
4. **Emit** — `engine` registers fonts, renders each page to the canvas, and
   writes the PDF alongside a machine-readable render report.

ReportLab’s invariant canvas supports byte repeatability when the edition,
its artwork, fonts, runtime and configuration are held fixed. The
[native repeat-render test](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/tests/test_engine.py#L194-L207)
compares two PDFs produced in one prepared environment. The reproducibility
chapter records the native build and artifact checks. The
[manuscript guide](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/docs/manuscript/README.md)
documents the separate Template pin, render and validation commands, and
reader outputs.
