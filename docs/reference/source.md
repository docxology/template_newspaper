# Engine import boundaries

Use the [API guide](../api/README.md) for the seven package exports listed
in the [initializer](../../src/newspaper/__init__.py). Use the
[module map](engine_modules.md) to find the implementation that owns
each part of the specimen build.

- `geometry` performs page and column arithmetic. `content` parses edition
  data. `config` uses the geometry module for page dimensions.
- `components` uses the content types and typography roles to construct
  flowables. `furniture` uses content, geometry, and typography when drawing
  fixed page elements. `layout` combines both for each page.
- `engine` loads config and content for the convenience build, prepares
  typography, iterates pages through `layout`, and returns the PDF result.
  The figure producer writes assets before this path when the edition uses
  generated figures.

The [architecture guide](../architecture.md) explains the separation between
fixed page elements and flowed content.
