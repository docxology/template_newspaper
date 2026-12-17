# Newspaper engine manuscript

The numbered chapters describe the layout engine. The [edition YAML](../../content/README.md)
and [newspaper renderer](../../scripts/20_render_newspaper.py) produce the 12-page
`output/pdf/the-triplicate.pdf`. Template produces the descriptive manuscript PDF,
HTML and slides specified in [the configuration](config.yaml).

To render the checked-out standalone source, use a disposable
[Template checkout](https://github.com/docxology/template/tree/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775)
at revision `ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775`. Prepare its [render toolchain](https://github.com/docxology/template/blob/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775/docs/guides/startup-and-setup.md),
including Pandoc and XeLaTeX. Copy the standalone source to
`projects/working/template_newspaper/` in that checkout. A populated project
directory there lets the renderer use the manuscript in this source snapshot.

From the Template checkout root, using its prepared environment:

```bash
uv run python scripts/pipeline/stage_03_render.py --project working/template_newspaper
uv run python scripts/pipeline/stage_04_validate.py --project working/template_newspaper
```

Inspect the PDF, web and slide output paths reported by the stages. The
[newspaper's SDK setup and native checks](../quickstart.md) are a separate
workflow. The [bibliography](references.bib) and [template
configuration example](config.yaml.example) sit next to the manuscript.
