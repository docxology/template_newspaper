# Specimen page files

Each YAML page in [the edition manifest](../../content/edition.yaml)
supplies a folio, department, template, and content items. The engine
loads the pages in manifest order.

| Folio | Page file | Department | Template |
| --- | --- | --- | --- |
| 1 | [`00_front_page.yaml`](../../content/pages/00_front_page.yaml) | Front Page | `front` |
| 2 | [`01_local_region.yaml`](../../content/pages/01_local_region.yaml) | Local & Region | `standard` |
| 3 | [`02_government.yaml`](../../content/pages/02_government.yaml) | City & County | `standard` |
| 4 | [`03_coast_environment.yaml`](../../content/pages/03_coast_environment.yaml) | Coast & Environment | `feature` |
| 5 | [`04_opinion.yaml`](../../content/pages/04_opinion.yaml) | Opinion | `opinion` |
| 6 | [`05_business_fishing.yaml`](../../content/pages/05_business_fishing.yaml) | Business & Fishing | `standard` |
| 7 | [`06_community_arts.yaml`](../../content/pages/06_community_arts.yaml) | Community & Arts | `standard` |
| 8 | [`07_sports.yaml`](../../content/pages/07_sports.yaml) | Sports | `standard` |
| 9 | [`08_education.yaml`](../../content/pages/08_education.yaml) | Education & Schools | `standard` |
| 10 | [`09_record_obituaries.yaml`](../../content/pages/09_record_obituaries.yaml) | Public Record & Obituaries | `standard` |
| 11 | [`10_classifieds.yaml`](../../content/pages/10_classifieds.yaml) | Classifieds & Marketplace | `classified` |
| 12 | [`11_weather_almanac.yaml`](../../content/pages/11_weather_almanac.yaml) | Weather & Almanac | `feature` |

Unrecognized page templates and box kinds raise a load-time error that
names the offending value and the allowed set. See the
[page schema](../syntax_guide.md#contentpagesnameyaml) for item shapes
and the [content editing rules](../../content/AGENTS.md) for source changes.
