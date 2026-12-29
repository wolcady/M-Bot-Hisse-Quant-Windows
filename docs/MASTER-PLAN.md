# M-Bot-Hisse-Quant Windows Master Plan

Status: Phase 1 foundation verified on Windows; Phase 2 UI integration is in progress  
Runtime: Windows 10/11, Python 3.12, PowerShell  
Design: accepted V0.33 prototype from `wolcady/Memobot-Hisse/design/v6/v0.33`, copied unchanged into this repository  
Scope: BIST and US equities; analysis and recommendations only; no broker connection or order submission; no options; autonomous backtest only

## Product flow

Local UI -> market analysis every 15 minutes during each market's session -> sector and universe analysis -> fundamental, technical, and quantitative evidence -> transparent recommendations -> simulated model portfolio and optional personal-position tracking -> reports and notifications.

## Phase 1 - Windows foundation and contracts

1. Define supported Windows versions, Python baseline, and reproducible setup.
2. Establish the package layout and local-only configuration.
3. Define typed records for instruments, data quality, analysis runs, recommendations, position events, backtests, reports, and notifications.
4. Add process health, structured logging, and explicit unknown/error states.
5. Create the versioned local API boundary and minimal runnable service shell.

Status: implemented. User confirmed the native Windows launcher and the root, health, and versioned status endpoints. The latest domain contracts were also imported successfully under Python 3.12.

Handoff prompt: Continue Phase 2 only. Preserve the exact archived V0.33 prototype. Make the local UI open from the Windows application and show real service state without presenting prototype values as live market information. Keep all source identifiers and filenames ASCII-only.

## Phase 2 - UI integration before market data

6. Copy the accepted self-contained V0.33 prototype and its manifest/source components into the new repository without editing the archived source.
7. Serve the UI from the local Windows application at `http://127.0.0.1:8765/`.
8. Connect the UI host to the local health API and show actual service, market-data, and analysis states.
9. Preserve prototype navigation and interactions, clearly labeling its sample values as design/demo data.
10. Verify the UI opens on Windows and that its service-state display updates after the service starts or stops.

Status: implementation is in progress; Windows browser verification is pending.

Handoff prompt: Continue Phase 2 only. Pull the latest `main`, run `./run.ps1`, and open `http://127.0.0.1:8765/`. Confirm the V0.33 screens and interactions appear, that the top status reflects `/health`, and that the demo label remains clear. Do not change the accepted visual design or start market-data integration until this UI check passes.

## Phase 3 - Market data and market analysis

11. Define provider adapter contracts, source attribution, entitlement/feed labels, and freshness metadata.
12. Implement BIST and US exchange-calendar access with explicit timezone/session boundaries.
13. Implement normalized latest and historical equity data access with adjustment policy and coverage/gap reporting.
14. Build market regime, benchmark, breadth, volatility, and session-context analysis.
15. Expose market-first analysis in the UI, refreshing every 15 minutes during each relevant market session and showing last success, data age, and failures.

Source constraints to resolve before enabling providers:
- Borsa Istanbul says market data is distributed in real time, delayed, and end-of-day through licensed data vendors. Do not assume a full BIST feed is free. Its official historical-data pages point to the BIST data store.
- Alpaca's free US stock feed is IEX, a single venue; consolidated SIP access is subscription-dependent, with 15-minute delayed SIP listed in standard access. Label feed scope and delay; do not treat IEX as whole-market breadth.
- The `exchange_calendars` project is an Apache-2.0 calendar library and registers XIST (Istanbul). Use it only for calendars, not as a market-data provider.

References: [Borsa Istanbul data dissemination](https://www.borsaistanbul.com/en/data/data-dissemination), [Borsa Istanbul historical-data sales](https://www.borsaistanbul.com/en/data/historical-data-sales), [Alpaca market-data API](https://docs.alpaca.markets/us/docs/about-market-data-api), [Alpaca stock bars](https://docs.alpaca.markets/us/reference/stockbars), [exchange_calendars source](https://github.com/gerrymanoim/exchange_calendars).

Handoff prompt: Continue Phase 3 only. Compare provider coverage, licensing, update delay, historical depth, corporate actions, symbols, cost, and personal-use terms. Keep adapters replaceable and label coverage. Never silently substitute a partial feed for a full-market feed.

## Phase 4 - Sector and universe analysis

16. Define market-specific symbol and instrument identity, listing state, currency, and sector provenance.
17. Build full BIST equity-universe ingestion and validation.
18. Build configurable US equity-universe ingestion, symbol resolution, and listing filters.
19. Calculate sector trends, relative strength, breadth, and risk summaries.
20. Add searchable sector/universe rankings and connect their filters and empty states to real application state.

Handoff prompt: Continue Phase 4 only. Keep BIST and US identities explicit and expose universe coverage, exclusions, and timestamps.

## Phase 5 - Extensible fundamental and technical analysis

21. Define versioned analysis-plugin metadata, inputs, outputs, market support, and health contracts.
22. Add point-in-time fundamental-data interfaces and initial fundamental analysis plugins.
23. Add technical-analysis plugins and shared indicator computation.
24. Add plugin registry, configuration, version history, and failure isolation.
25. Show each plugin's evidence, contribution, missing inputs, and source timestamps in the UI.

Handoff prompt: Continue Phase 5 only. New analysis must use the shared plugin contract. Preserve missing/late states and point-in-time financial data rules.

## Phase 6 - Quant engine and autonomous backtest

26. Define factor methods, normalization, universe-aware ranks, and reproducible provenance.
27. Implement quant scores with visible component contributions, eligibility, and data sufficiency.
28. Record candidates, vetoes, decisions, input snapshots, and method versions.
29. Run autonomous, queued backtest research with progress, safe cancellation, and resumable jobs; do not add manual backtest creation.
30. Add cost-aware, time-correct validation, walk-forward/out-of-sample results, drawdown, expectancy, and comparisons to Quant Lab.

Handoff prompt: Continue Phase 6 only. Show quant and backtest lineage, failures, costs, sample sizes, and out-of-sample evidence. Never label synthetic or incomplete results as validated performance.

## Phase 7 - Recommendation cards and model portfolio

31. Define recommendation lifecycle, expiry, update/invalidation rules, and immutable decision snapshots.
32. Calculate entry range, stop, targets, quantity, capital, and sizing rationale.
33. Calculate expected return, risk, reward/risk, and horizon only where evidence supports each value.
34. Present market, sector, fundamental, technical, quant, and backtest evidence on detailed cards.
35. Maintain a simulated model portfolio that is separate from personal investments.

Handoff prompt: Continue Phase 7 only. Make buy/hold/exit recommendations explainable; distinguish scenario return from probability-weighted expected return and show unsupported values as unavailable.

## Phase 8 - Personal investment tracking and alerts

36. Record user-entered buys, adds, partial sales, and full sales; never submit an order.
37. Track average cost, fees, realized/unrealized P&L, and position history.
38. Compare personal positions with current market, recommendation, and risk state.
39. Alert on take-profit, stop, invalidation, recommendation expiry, and stale data.
40. Keep personal transactions, model portfolio, and recommendation archive separate.

Handoff prompt: Continue Phase 8 only. All personal trades are user-entered records. Confirm alerts are deduplicated and tied to the source data/run that triggered them.

## Phase 9 - Reports, notifications, and operations

41. Generate daily, weekly, and monthly market, recommendation, and portfolio reports.
42. Add report archive, preview, and delivery status.
43. Add notification inbox, read state, deduplication, and channel preferences.
44. Show actual service, worker, data-provider, scheduler, and queue telemetry in the control room.
45. Document local backup/restore and Windows troubleshooting.

Handoff prompt: Continue Phase 9 only. Report delivery and alerts must show actual success/failure, timestamps, and source context. No external message should be sent without explicit user authorization.

## Phase 10 - Integration and acceptance

46. Connect all screens to application services while preserving the accepted V0.33 design language.
47. Verify Windows startup, stop/restart, persistence, and graceful provider/worker failures.
48. Verify ASCII-only source, identifiers, filenames, and configuration keys.
49. Walk through market -> analysis -> recommendation -> model portfolio/personal tracking -> report/notification with observable evidence.
50. Close with known limits, reproducible Windows steps, and the next-phase handoff prompt.

Handoff prompt: Continue Phase 10 only. Verify end-to-end behavior in the Windows UI, keep evidence tied to real state, and list known limitations before declaring completion.

## Market cadence and stale-data policy

- Run an initial market analysis on each market day and refresh every 15 minutes while that market is open. Use the exchange calendar and timezone for each market; BIST and US sessions do not share a clock.
- Record scheduled time, actual run time, source timestamp, data age, coverage, state, and failure reason. Display last successful run and scheduler health.
- Recompute regime, benchmark moves, breadth, sector leadership, volatility, and relevant news/event context before refreshing stock recommendations.
- Compare intraday movement with prior closes and market breadth. A single prior-session fall followed by a sharp rise is context, not an automatic buy/sell rule.
- Mark delayed, partial, stale, or failed feeds. Suppress or flag affected recommendations under explicit rules; never present an old run as current.
- Keep cadence configurable by market. A provider outage must not stop the UI or hide last-known timestamps.

## Non-goals

- Broker/account connectivity and order submission.
- US options or options analytics.
- Manual backtests.
- WSL2/Linux-only execution.
- Paid cloud jobs or production deployment.
- Claims of real performance from synthetic prototype values.

## Completion rule

A task is complete when its behavior is observable in the Windows application, state is based on actual application data, and limitations are documented. A plan checkbox or CI pass alone does not establish completion.

## Current state and next action

- Repository: `wolcady/M-Bot-Hisse-Quant-Windows`, branch `main`.
- Phase 1 foundation and typed contracts are verified on Windows.
- The accepted V0.33 prototype is now archived unchanged in `ui/prototype/v0.33`.
- The local application is being changed to serve a UI host at `/`; the host will poll `/health` and show real process/feed/analysis state.
- The UI prototype's existing sample values remain demo-only. No market provider is connected.
- Python structure follows the PyPA `src` layout. HTTP routes and server lifecycle are split into `interfaces/http/`; `app.py` remains the composition root. Ruff is configured for Python 3.12 in `pyproject.toml`.
- Module-size and dependency-boundary rules are documented in `docs/PYTHON-ENGINEERING-STRUCTURE.md`.

Next: pull the latest `main`, run the application, and verify the browser UI and status line on Windows. Do not move on to data-provider code until that succeeds.
