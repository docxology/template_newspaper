# Reproducibility

The artifact is produced by a deterministic, three-step chain that the
repository pipeline runs as Stage-02 analysis scripts, in lexicographic order:
`00_preflight.py` confirms the dependencies import and the edition loads and
validates; `10_generate_figures.py` writes the halftone scenes and charts to
`output/figures/`; and `20_render_newspaper.py` renders the twelve pages to
`output/pdf/the-triplicate.pdf` and emits a machine-readable render report
(`output/data/render_report.json`) plus a human summary. ReportLab opens the canvas in `invariant` mode. The native repeat-render
test compares two PDF byte streams with the same edition, installed fonts,
artwork, runtime and configuration. A different font inventory can change
line fitting and output, so report the resolved faces when comparing builds.

The [native tests](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/tests/test_engine.py) check the specimen PDF,
twelve pages, layout findings, and overset. The native preview steps use
`pdfinfo` to read the PDF dimensions. The project reviews page images for
visual acceptance. Ruff and mypy are separate static checks.

The [native verification guide](https://github.com/docxology/template_newspaper/blob/main/docs/quickstart.md#run-the-native-checks)
gives the current pytest command. The
[coverage configuration](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/pyproject.toml#L61-L69)
counts branches and statements and sets a 90% floor. Record the exact
revision and environment when reporting a coverage result.

The [claim-ledger guide](https://github.com/docxology/template_newspaper/blob/main/docs/reference/claim_ledger.md)
distinguishes authored source anchors, such as the figure generator, from
generated artifacts such as the PDF and render report.
