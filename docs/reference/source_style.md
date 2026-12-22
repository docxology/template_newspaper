# Source style and native typography

Use type annotations and small, single-purpose functions. Use frozen dataclasses
for value objects such as geometry and configuration. Keep `geometry`,
`content`, and `config` independent of ReportLab. Keep edition copy in
`content/` and use the logical font roles in the engine. The
[prepared runtime](../quickstart.md#prerequisites) uses Python 3.14 or 3.15
and the Template SDK.

## Native PDF font order

The [font registration code](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/src/newspaper/typography.py#L39-L118)
tries these candidates in order for each role and uses the listed Base-14
face when none of its installed candidates loads.

| Role | Installed candidates in order | Base-14 fallback |
| --- | --- | --- |
| Display regular | Didot regular, Baskerville regular, Hoefler Text regular | Times-Roman |
| Display bold | Didot bold | Times-Bold |
| Body regular, bold, italic and bold italic | The matching Georgia face for each style | Times-Roman, Times-Bold, Times-Italic and Times-BoldItalic, respectively |
| Sans labels, regular and bold | The matching Arial face | Helvetica and Helvetica-Bold, respectively |

The Didot collection uses index 0 for regular and index 2 for bold.
Rendering calls in `components.py` and `furniture.py` consume the resolved
`Fonts` roles. The [Base-14 specimen test](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/tests/test_engine.py#L53-L76)
renders the twelve existing pages with explicit fallback faces and checks
that they fit. The [publishing guide](../publishing.md) covers the separate
font asset used by the Template manuscript in HTML.
