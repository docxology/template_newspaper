# Edition inputs

[`content/edition.yaml`](../../content/edition.yaml) owns the masthead,
render settings, and ordered list of [page files](edition_pages.md). Edit
the YAML to change the fictional specimen. The masthead pays homage to the
real Crescent City *Triplicate*. Use the [syntax guide](../syntax_guide.md)
for field definitions and the [forking guide](../forking_guide.md) to adapt
the edition.

## Loader contract

[`load_edition(content_dir)`](../../src/newspaper/content.py) reads the
manifest and returns an `Edition` whose pages follow manifest order. It
requires a masthead nameplate, city, state, and date and a nonempty list
of page filenames. Use paths relative to `content/pages/` to keep editions
portable. The loader checks where each path resolves and requires the file
to be inside that directory. Duplicate resolved files are rejected. Each parsed folio must be
positive and unique within the edition.

Missing manifests and page files raise `FileNotFoundError`. A page path
outside the pages directory, a repeated file or folio, or a non-list
`rail` or `main` raises `ValueError`. An omitted or null `rail` or `main`
becomes an empty list.
The [loader tests](../../tests/test_content.py) cover missing files, path
containment, duplicate files and folios, omitted or invalid content
sections, and folio order in the 12-page specimen.

The separate
[`load_newspaper_config(content_dir)`](../../src/newspaper/config.py)
reads the same manifest's `render` block. See the
[Python interfaces](../api/README.md) for the renderer's inputs and results.
