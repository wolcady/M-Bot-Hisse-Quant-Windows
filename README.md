# M-Bot-Hisse-Quant

A Windows-first personal equity research assistant for BIST and US stocks.

## Scope

- Analyze the full supported BIST stock universe and US equities.
- Start with market and sector analysis, then analyze and rank individual stocks.
- Combine fundamental, technical, and quantitative analysis through extensible plugins.
- Produce transparent recommendation cards with entry, target, stop, sizing, expected return, risk, horizon, and evidence.
- Run autonomous backtests; there is no manual backtest workflow.
- Maintain a separate simulated model portfolio and a user-entered personal investment ledger.
- Provide report and notification centers.
- Never connect to a broker or send orders. US order execution and options are out of scope.

## Platform

Windows is the target runtime. WSL2 is not required. The project will define and verify a reproducible Windows setup before adding analysis engines.

## Design reference

The accepted UI reference is the V0.33 prototype archived at:
https://github.com/wolcady/Memobot-Hisse/tree/main/design/v6/v0.33

Treat it as a visual and interaction reference. Do not modify the source design. The prototype uses synthetic data and does not prove that any backend engine is implemented.

## Development rules

- Source code, identifiers, filenames, and configuration keys use ASCII characters only.
- Keep market adapters, analysis plugins, quant research, backtest workers, portfolio tracking, reports, and notifications behind explicit interfaces.
- A task is complete when its behavior is connected to the UI and observable with real application state; a task label or successful CI run alone is insufficient.
- No broker credentials, order APIs, options, paid cloud execution, or deployment are part of the initial project.

## Local development shell

Requires Python 3.12 on Windows. From PowerShell, run `./run.ps1`, then open `http://127.0.0.1:8765/health` or `http://127.0.0.1:8765/api/v1/status`. The current service is a foundation-only health shell; it has no market feed, analysis, recommendations, or persistent storage. Stop with Ctrl+C.

Windows verification steps are in [docs/WINDOWS-SETUP.md](docs/WINDOWS-SETUP.md). The local API contract is in [docs/API-CONTRACT.md](docs/API-CONTRACT.md).\n\nSee [docs/MASTER-PLAN.md](docs/MASTER-PLAN.md) for the phased plan.
