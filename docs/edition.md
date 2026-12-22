# The Triplicate specimen

A **12-page US Tabloid (11″ × 17″) edition**, `output/pdf/the-triplicate.pdf`:

| Page | Section | Layout features |
|-----:|---------|-----------------|
| A1 | Front Page | Nameplate, ears, left rail (index/weather/refers), spanning lead headline, drop cap, halftone art, pull quote |
| A2 | Local & Region | Section lead, "Around Del Norte" briefs, multi-story flow |
| A3 | City & County | Council lead, public-notices box, government briefs |
| A4 | Coast & Environment | Feature lead (jump from A1), tsunami-prep sidebar, charts |
| A5 | Opinion | Staff masthead, editorial, letters, signed column, "Today in History" |
| A6 | Business & Fishing | Dungeness landings chart, dock-price table, business briefs |
| A7 | Community & Arts | Lighthouse feature, weekly calendar table, arts briefs |
| A8 | Sports | Game lead, prep scoreboard + standings tables |
| A9 | Education & Schools | Pelican Bay degree feature, school notes |
| A10 | Public Record & Obituaries | Obituaries, sheriff's log, vital records, legal notices |
| A11 | Classifieds & Marketplace | Dense flowing ads, service/worship directories, display ads |
| A12 | Weather & Almanac | 7-day chart, tide curve, regional/marine tables, long history feature, colophon |

The native renderer tries Didot, Georgia, and Arial for the display, body,
and label roles. See the [source style guide](reference/source_style.md)
for the full candidate order and the role-specific Base-14 fallbacks.

**Color & advertising.** The editorial type is monochrome by design, but the
template fully supports **color**: color figures (any RGB PNG), a
color-capable **display-ad** system (logo, tint, accent, border styles) with
worked examples on several pages, and an opt-in **spot color** for the masthead
and section flags (`render.spot_color: true`).

The masthead pays homage to Crescent City’s *Del Norte Triplicate*.
[Cal Poly Humboldt’s newspaper history](https://www.humboldt.edu/special-collections/northwestern-california-newspapers-del-norte-region)
dates that title’s formation to 1912 and traces one predecessor,
the *Del Norte Record*, to 1879. The specimen’s stories and bylines are fictional.
