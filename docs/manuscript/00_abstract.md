# Abstract

We present `template_newspaper`, a pure-Python engine that renders a complete
twelve-page, tabloid-size PDF from structured YAML content. The specimen’s
masthead pays homage to Crescent City’s *Del Norte Triplicate*, a title formed
in 1912 according to [Cal Poly Humboldt’s newspaper history](https://www.humboldt.edu/special-collections/northwestern-california-newspapers-del-norte-region).
The engine demonstrates
designed multi-column page layout — nameplate and ears, spanning headlines,
flowing column frames with an optional rail, drop caps, pull quotes, ruled
modular boxes, data tables, halftone “engraving” figures and running folios —
while keeping a strict separation between *content* (data) and *engine* (code):
an edition using existing layouts is a data edit. The layout strategy is a hybrid
in which fixed *furniture* is drawn directly on the canvas to establish where
the column grid begins, after which body copy moves as whole flowables through
ReportLab column frames, with headings kept beside their opening content.
The native render report records page count, layout issues and overset. The
same research-template pipeline also renders and validates this manuscript.
