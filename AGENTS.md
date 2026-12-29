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
- Organize Python code by responsibility under the existing `src` layout; keep `app.py` as a composition root.
- Aim for 200-400 lines per hand-written Python module. Review at 500 lines and require documented sign-off above 800 lines.
- Run Ruff for lint and formatting as part of the lightweight development workflow; do not add broad test suites without a specific behavior to verify.
- Keep changes small and scoped to the current phase.

## Approved master plan and phase discipline

- docs/MASTER-PLAN.md V1.0 is authoritative: 16 phases and 96 tasks.
- Scan BIST full equity universe and eligible US equities. Refresh market context every 15 minutes during each exchange session.
- New-entry technical scanning is forbidden unless fundamental eligibility is PASS. FAIL and UNKNOWN are excluded with recorded reasons. Existing positions remain monitored for risk and exits.
- Implement nine fundamental modules and sixteen independent technical strategy candidates through versioned plugin contracts.
- Optimize bounded parameters and weights only with chronological validation, locked OOS evidence, champion-challenger gates, shadow testing, versioning and rollback. No forced buy or uncontrolled self-modification.
- Keep separate BIST and US model portfolios and an independent personal ledger.
- Use one CI workflow. Keep dependencies minimal and reproducible; benchmark Windows compatibility and licensing before accepting repositories.
- Preserve V0.33 design and replace demo values with real state screen by screen.
- At each phase close, record evidence, open risks, dependency decisions, local tasks and a detailed next-chat handoff. Do not claim unverified completion. Keep main pull-ready.
