# Typography and Figures

The native PDF renderer assigns display, body, and label roles through
`typography.register_fonts()`. It tries Didot for display, Georgia for
body text, and Arial for labels, with the additional display candidates
and Base-14 fallbacks listed in the [native typography reference](https://github.com/docxology/template_newspaper/blob/main/docs/reference/source_style.md).
The engine uses the resolved roles when drawing furniture and composing
content. The explicit Base-14 specimen test verifies that the existing
twelve pages fit with Times and Helvetica. Resolved faces can change line
fitting and which flowables fit into a column.

The Didot font collection uses subfont index 0 for regular display and
index 2 for bold. The candidate table in `typography.py` records those
indices. Check the generated PDF and page images when changing fonts.

The figure generator produces six editorial halftone scenes with Pillow
and three monochrome charts with Matplotlib. It also produces four RGB
display-ad graphics. The figure tests check that the generator returns
thirteen nonempty files and that all four ad builders produce RGB images.
The layout uses a
labelled placeholder when it cannot load an editorial figure image.
