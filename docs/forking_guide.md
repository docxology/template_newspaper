# Forking Guide — make it *your* paper

Use the existing layouts to adapt the masthead, stories, and page order by
editing `content/`. New layout behavior, typography rules, or procedural
art require changes to the relevant engine modules.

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

Each file in `content/pages/` declares a page. Replace stories, boxes, and
figures using the [syntax guide](syntax_guide.md). The `pages:` list in
`content/edition.yaml` sets print order. Keep the list nonempty and use
distinct page files and positive, unique folios. The
[edition input reference](reference/edition_inputs.md) describes the loader
rules.

## 3. Bring your own art

Set a figure's `path` to a local image. Use a project-relative path for
portability. Keep authored images in a separate folder such as `content/art/`
so the generated figure directory can be rebuilt independently. Missing
figure images render as placeholders.

The specimen's procedural art is built by
[`generate_all`](../src/newspaper/figures.py). Extend that module only when
you want the project to generate new assets as part of its figure build.

## 4. Tune the look (optional)

- Trim size, columns, rail width, gutter: `edition.yaml` → `render`.
- Type scale, colors, and fonts: [typography module](../src/newspaper/typography.py).
- Page templates: `front | standard | opinion | feature | classified`. Only
  `front` (nameplate) and `classified` (dense grid) change the layout path;
  `standard`/`opinion`/`feature` share the standard inside-page furniture and are
  semantic/section tags — distinct looks (A5 masthead, A4 jump) come from the
  page's *content* blocks, not the template.

## 5. Render and verify

Prepare the project environment using the [quickstart prerequisites](quickstart.md#prerequisites).
Follow the [specimen build](quickstart.md#build-the-specimen-edition) from
the project directory. The native renderer writes
`output/pdf/<output_basename>.pdf`, using `render.output_basename` from
`content/edition.yaml`. Run the [native checks](quickstart.md#run-the-native-checks)
and inspect the rasterized pages using the quickstart’s visual-review steps.

## Common adaptations

| You want… | Do this |
|-----------|---------|
| A 4-page program | list four distinct page files in print order |
| A broadsheet | `render: { page: broadsheet }` |
| No left rail on the front | remove the `rail:` block, set `rail_enabled: false` |
| A wider, magazine-y feel | `columns: 3` on feature pages |
| A pure classifieds flyer | one `classified` page with many `generic` boxes |
