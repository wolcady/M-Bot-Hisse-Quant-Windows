# Python engineering structure

## Decision

Use the `src` package layout already established in this repository. Follow the Python Packaging Authority's `pypa/sampleproject` for packaging metadata and source layout, and borrow the source/docs/tests separation used by PyScaffold. Do not copy either template wholesale: this is a local Windows application, and extra release, publishing, and environment layers would add work without helping the current product.

References:
- [PyPA sampleproject](https://github.com/pypa/sampleproject) is the packaging tutorial example and uses `src`.
- [Python Packaging User Guide: src vs flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) explains why source packages should be isolated from repository configuration and other top-level files.
- [PyScaffold](https://github.com/pyscaffold/pyscaffold) is a maintained example of keeping application source, tests, docs, and tooling configuration in separate areas.
- [Ruff configuration](https://docs.astral.sh/ruff/configuration/) is the selected source lint/format configuration approach.

## Target layout

Keep feature code in focused Python packages under `src/mbot_hisse_quant`. Keep local UI assets at the repository-level `ui/` directory and documentation at `docs/`.

```text
src/mbot_hisse_quant/
  app.py
  config.py
  domain/
    contracts.py
  application/
    market_analysis/
    recommendations/
    portfolio/
  infrastructure/
    market_data/
    storage/
    reporting/
    notifications/
  interfaces/
    http/
      handler.py
      server.py
  quant/
  backtest/
tests/
  unit/
  integration/
ui/
docs/
```

Create a subpackage when it has a real responsibility and callers. Avoid empty placeholder packages. Keep imports directional: interfaces call application services; application code depends on domain contracts and ports; infrastructure implements ports. Domain code must not import HTTP handlers, provider SDKs, or UI code.

## Module size and responsibility

- One module should have one primary reason to change.
- Aim for 200-400 lines for hand-written Python modules.
- At 500 lines, review whether responsibilities can be split along a stable boundary.
- Do not merge a hand-written application module over 800 lines without a documented reason and reviewer sign-off.
- Generated files, data snapshots, and the archived UI prototype are not subject to Python module limits.
- Splitting a file into tiny fragments is not a goal. Keep related behavior together when that improves navigation and makes ownership clear.

File size by itself does not prevent runtime bugs. Focused boundaries make code easier to read, type-check, review, and test.

## Static checks and tests

- Use Ruff from `pyproject.toml` for linting and formatting.
- Keep Python target version at 3.12 and configure the source root explicitly.
- Add focused unit tests for domain calculations and provider normalization, plus a small number of service/UI integration checks as behavior is implemented.
- Do not treat a linter or passing tests as proof that market data, analysis, or recommendations are correct. Runtime state and data provenance must also be visible.
- Keep the default Windows launcher free of development-tool installation. Developers can opt in to the `dev` extra.

## ASCII source rule

Python module names, identifiers, environment variables, route names, JSON keys, and configuration keys must use ASCII only. Localized text belongs in UI content and can use Turkish characters.
