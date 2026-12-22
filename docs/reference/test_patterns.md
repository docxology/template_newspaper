# Test Patterns

The [native check command](../quickstart.md#run-the-native-checks) measures
branch-inclusive coverage and enforces the 90% floor defined in
[the coverage configuration](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/pyproject.toml#L61-L69).

- The [real-edition test](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/tests/test_engine.py#L11-L37)
  loads the specimen content, writes a temporary PDF and checks its header,
  twelve pages in the PDF and render result, and the absence of overset or
  layout issues. The [preview steps](../quickstart.md#inspect-it-like-the-engines-authors-do)
  cover native page size and visual inspection.
- The [two-page synthetic test](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/tests/test_engine.py#L132-L175)
  exercises the `front` and `classified` templates, including the lead story,
  rail, missing-image placeholder and classified boxes. The
  [page schema](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/src/newspaper/content.py#L25-L30)
  lists all five accepted template names.
- For structural loader errors, assert the offending value or field and the
  expected diagnostic. The [component tests](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/tests/test_components.py#L122-L153)
  cover placeholders for missing or unreadable images.
- Write test outputs to `tmp_path`. Keep the tracked publication snapshot
  separate from a test run.
