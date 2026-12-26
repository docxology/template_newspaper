# Newspaper interfaces

The installed Python package is `newspaper`. Its
[initializer](../../src/newspaper/__init__.py) lists the seven exports below.
Use the [local setup](../quickstart.md#prerequisites) to prepare the dependencies.

| Export | Contract |
| --- | --- |
| [`NewspaperConfig` and `load_newspaper_config(content_dir)`](../../src/newspaper/config.py) | Read the `render` mapping from `edition.yaml`, apply defaults, and reject unsupported keys and geometry. The configuration supplies trim, columns, spot color, and the PDF basename. See the [edition inputs](../reference/edition_inputs.md). |
| [`Edition` and `load_edition(content_dir)`](../../src/newspaper/content.py) | Parse `edition.yaml` and its ordered page files into the masthead and typed page, story, box, figure, and ad records. See the [loader contract](../reference/edition_inputs.md#loader-contract). |
| [`render_edition(edition, config, *, project_root, output_path, fonts=None)`](../../src/newspaper/engine.py) | Render supplied data to the requested PDF. Pass a `Fonts` instance to select the registered faces explicitly. The renderer creates parent directories and returns the page audit. |
| [`build_and_render(project_root, *, content_dir=None, output_path=None)`](../../src/newspaper/engine.py) | Load the configuration and edition and render them. Defaults to `content/` and `output/pdf/<configured basename>.pdf` under the project root. Run the figure producer first when the edition uses generated figures. |
| [`RenderResult`](../../src/newspaper/engine.py) | Records the PDF path, page count, oversets, layout issues, and per-page audit. `all_pages_fit` is false if an overset or layout issue was recorded. `to_dict(relative_to=project_root)` makes a path beneath that root relative and converts page keys to strings. |

## Local commands

The [script guide](../reference/scripts.md) lists preflight, figure production,
and PDF assembly. These are checkout-local Python scripts. The package metadata
declares no installed command or HTTP service. The PDF script takes
`--project-root PATH` and writes a [JSON report and text summary](../output_conventions.md).
It exits with status 1 on zero pages or, by default, on overset. The
`--allow-overset` flag permits a PDF with dropped content for diagnosis.
For acceptance, check `all_pages_fit` in the report as well as the exit status.

## Internal modules

Follow the [engine map](../reference/engine_modules.md) for geometry, font
registration, flowables, page furniture, and content flow. The [rendering
pipeline](../rendering_pipeline.md) explains how the scripts compose them and
where the Template manuscript renderer starts.

- [Generated API index](index.md)
