# Repository instructions

## Product scope

This is a Windows-first, local personal research assistant for BIST and US equities.

- Begin with market analysis, then sector and stock analysis.
- Support fundamental, technical, and quantitative analysis via extensible plugins.
- Backtests are autonomous. Do not add a manual backtest workflow.
- Keep the simulated model portfolio separate from the user's manually entered personal investments.
- Do not add broker connectivity, order submission, options, deployment, or paid cloud execution.

## Design

Use the accepted V0.33 archive in wolcady/Memobot-Hisse/design/v6/v0.33 as the visual and interaction reference. Do not edit that source design. Synthetic prototype values are not backend evidence.

## Source standard

All code, identifiers, filenames, and configuration keys must be ASCII-only. User-facing UI text may be localized separately from source identifiers.

## Implementation discipline

- Prefer maintained, stable dependencies and verify licenses before adoption.
- Keep provider access behind adapters and analysis methods behind versioned plugin contracts.
- Report unknown, stale, or incomplete data as such; never fabricate live metrics.
- Keep long-running research outside the UI request thread and expose queue, progress, result, and failure state.
- Do not mark a task complete until the behavior is visible in the UI and its runtime state can be inspected.
- Keep changes small and scoped to the current phase.
