# Publication metadata

The [manuscript configuration](manuscript/config.yaml) records the GitHub
repository, concept and version DOIs, and declared publication destinations.
The [example configuration](manuscript/config.yaml.example) provides placeholders
for forks. Citation sidecars remain in the project root.

The checked-out manuscript, [CITATION.cff](../CITATION.cff),
[codemeta.json](../codemeta.json) and [.zenodo.json](../.zenodo.json)
describe the intended version 2.0.0. It is unreleased. CodeMeta’s
`dateModified` records the version alignment. Leave `date-released` out of
the citation until publication.

The [archived Zenodo manuscript](https://zenodo.org/records/20932039) remains
version 1.0.2. The concept DOI identifies the record across deposit versions. The
[GitHub releases](https://github.com/docxology/template_newspaper/releases)
track software releases separately and include v1.0.3. Treat the configured
publication destinations as recorded links for the archived release. Check
each platform's current status independently.

From the [pinned Template checkout](manuscript/README.md),
regenerate the root README status block with the explicit configuration path:

```sh
uv run python -m infrastructure.publishing.status_report \
  --project "$project" --config "$project/docs/manuscript/config.yaml" --write
```

The generated footer at the pinned revision uses the legacy config path. Use the
explicit `--config` argument above when regenerating from this checkout.

The tracked [output snapshot](../output/) accompanies the published version.
Build new output in a disposable checkout when verifying changes. Update the
snapshot only when preparing a release.

## Generated manuscript web fonts

Keep the HTML and its `assets/` directory together when moving or publishing
the manuscript web output. The [archived index](../output/web/index.html) and
its chapter pages load the same relative classic script,
[`assets/source-web-fonts.js`](../output/web/assets/source-web-fonts.js).
This is generated output owned by Template. From the prepared checkout in
the [manuscript guide](manuscript/README.md), generate it with Stage 03:

```sh
uv run python scripts/pipeline/stage_03_render.py --project working/template_newspaper
```

At the documented Template pin, the [shared asset writer](https://github.com/docxology/template/blob/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775/infrastructure/rendering/_shared_web_fonts.py)
publishes one script per HTML output directory and leaves an identical
existing file in place. The [font generator and loader](https://github.com/docxology/template/blob/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775/infrastructure/rendering/_web_font_assets.py)
embed the twelve unmodified [Liberation 2.1.5 faces](https://github.com/liberationfonts/liberation-fonts/tree/2.1.5),
four styles each of Mono, Sans, and Serif. The script retains the bundled
[SIL Open Font License 1.1](https://github.com/docxology/template/blob/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775/infrastructure/rendering/assets/fonts/liberation/OFL.txt)
and the local LZMA-JS decoder's [MIT notice](https://github.com/docxology/template/blob/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775/infrastructure/rendering/assets/fonts/LZMA-JS-LICENSE.txt).
The [font provenance record](https://github.com/docxology/template/blob/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775/infrastructure/rendering/assets/fonts/liberation/provenance.json)
lists per-face hashes and notes the whitespace normalization in the bundled
OFL text. The [vendor notes](https://github.com/docxology/template/blob/ce983dbf5f0bb7cca7cd0f012ccb6be9e36a2775/infrastructure/rendering/assets/fonts/README.md)
identify the decoder's upstream revision.

The script carries a `lzma-alone-base64-v1` stream and a `faces` array.
Each entry declares the face's `family`, `style`, `weight`, `bytes`, and
`sha256` digest. In the archived snapshot, the script is 1,975,181 bytes and
the decoded font bodies total 4,359,164 bytes.

In each document, the local loader decodes and checks the embedded font bytes,
then loads each face into that document's `document.fonts`. The loader publishes
its completion promise as `window.templateSourceFontsPromise` and, on success,
its per-face observations as `window.templateSourceFontBuffers`. It records
loading failures in `window.templateSourceFontError`. These are page-local
observations. The loader requests no remote font fallback. The stylesheet
provides fallback font stacks such as Times New Roman and Courier New.

The [archived manifest](../output/reports/artifact_manifest.json) records the
script's size and hash. The [archived provenance report](../output/reports/rendered_provenance.json)
binds that manifest to the retained snapshot. The tracked asset matches the
script at the documented Template pin byte for byte. The original render
invocation has not been reconstructed.
