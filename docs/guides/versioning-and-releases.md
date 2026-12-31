# Versioning and releases

`template_newspaper` uses Semantic Versioning (or CalVer `YYYY.MM.DD[.N]`). The version
must agree in `pyproject.toml`, the package `__version__` when present,
`CITATION.cff`, `codemeta.json`, `.zenodo.json`, and the newest versioned
`CHANGELOG.md` heading.

The [publishing guide](../publishing.md) distinguishes the intended `2.0.0`
version from the archived manuscript.

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
