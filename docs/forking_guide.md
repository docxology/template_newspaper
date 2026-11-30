# Forking Guide — make it *your* paper

Because content is data, turning *The Triplicate* into a different title is an
edit to `content/`, not to `src/`.

## 1. Rename the masthead

Edit `content/edition.yaml` → `masthead`:

```yaml
masthead:
  nameplate: "The Campus Daily"
  city: "Your Town"
  state: "Your State"
  date: "Monday, September 1, 2025"
  motto: "Independent since 2025"
  established: "2025"
  weather_strip: "TODAY: Sunny, 75°"
```

## 2. Rewrite the pages

Each file in `content/pages/` is a self-describing page. Replace the stories,
boxes and figures with your own (see the [edition schema](syntax_guide.md)). To change the
number of pages, edit the `pages:` list in `edition.yaml` — the engine adapts to
any count.

## 3. Bring your own art

Store custom artwork in `content/assets/`. Use a path relative to the
repository root, such as `content/assets/harbor-photo.png`, in a figure
`path` or an ad `graphic` field. Commit the source images with the edition
before using the [detached manuscript build](quickstart.md#render-the-descriptive-manuscript),
which moves the previous `output/` directory aside.

The shipped art uses deterministic Pillow halftones and Matplotlib charts.
For new procedural scenes or charts, extend `generate_all` in
[`src/newspaper/figures.py`](../src/newspaper/figures.py). The generator
writes to the configured `figures_dir`. Missing images render as placeholders.

## 4. Tune the look (optional)

- Trim size, columns, rail width, gutter: `edition.yaml` → `render`.
- Type scale, colors, fonts: `src/newspaper/typography.py` (the *only* place a
  font is named).
- Page templates: `front | standard | opinion | feature | classified`. Only
  `front` (nameplate) and `classified` (dense grid) change the layout path;
  `standard`/`opinion`/`feature` share the standard inside-page furniture and are
  semantic/section tags — distinct looks (A5 masthead, A4 jump) come from the
  page's *content* blocks, not the template.

## 5. Render and verify

From the repository root, follow the
[quickstart build steps](quickstart.md#build-the-specimen-edition) to install
the locked dependencies, run preflight, generate the figures, and render.

With Poppler installed, set `basename` to `render.output_basename` in
[`content/edition.yaml`](../content/edition.yaml) and inspect every raster page.

```bash
basename=the-triplicate
preview=$(mktemp -d)
pdftoppm -png -r 100 "output/pdf/$basename.pdf" "$preview/page"
```

## Common adaptations

| You want… | Do this |
|-----------|---------|
| A 4-page program | trim `pages:` to 4 files |
| A broadsheet | `render: { page: broadsheet }` |
| No left rail on the front | remove the `rail:` block, set `rail_enabled: false` |
| A wider, magazine-y feel | `columns: 3` on feature pages |
| A pure classifieds flyer | one `classified` page with many `generic` boxes |
