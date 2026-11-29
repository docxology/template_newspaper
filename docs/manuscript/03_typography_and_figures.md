# Typography and Figures {#sec:typography-and-figures}

A newspaper's voice is its type. For the regular display face the engine tries
Didot, Baskerville, then Hoefler Text. Didot is the macOS choice for bold
display. Georgia supplies the body variants when available, and Arial supplies
sans kickers and labels. When a Georgia face cannot be registered, the engine
tries the corresponding STIXGeneral face packaged with Matplotlib. The final
fallbacks are ReportLab's Base-14 Times for display and body and Helvetica for
sans labels. Font metrics can change line breaks.

Only the typography module names a font. The rest of the engine uses `Fonts`
roles such as the bold and italic body variants, so a change of typeface touches
one file. The A12 colophon names the display and body families selected for the
PDF.

A subtle lesson is recorded in the code: the bold weight inside a `.ttc` font
collection is at a face-specific subfont index. Didot's collection orders its
faces Regular, Italic, Bold; an early render produced *italic* headlines because
the bold index was assumed to be one rather than two. The fix — and the comment
that now guards it — came from inspecting the rendered raster, not the source.

Figures are generated in the monochrome idiom of newsprint by two means. Photo-
graphic elements — the harbor, the lighthouse, the redwoods — are procedural
grayscale scenes drawn with Pillow and passed through a forty-five-degree
halftone screen, so they read as classic dot-screened newspaper photographs.
Data graphics — a seven-day forecast, a tide curve, a Dungeness-crab landings
bar chart — are rendered with Matplotlib in black and gray with serif labels, so
they sit naturally beside the type rather than fighting it. A missing image file
degrades to a clearly labelled placeholder, never a crash.
