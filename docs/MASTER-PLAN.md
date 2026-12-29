# M-Bot-Hisse-Quant Windows Master Plan

Status: Phase 1 foundation implemented; native Windows runtime verification pending  
Runtime target: Windows  
Design reference: V0.33 archived in wolcady/Memobot-Hisse/design/v6/v0.33  
Execution scope: local/paperless analysis only; no broker orders, options, deployment, or paid cloud execution.

## Product flow

Market analysis (refresh every 15 minutes) -> sector analysis -> stock universe scan -> fundamental/technical/quant analysis -> transparent recommendation -> model portfolio and optional personal tracking -> reports and notifications.

## Phase 1 - Windows foundation and contracts

1. Define supported Windows versions, Python/runtime baseline, and reproducible setup.
2. Establish the application package layout and configuration boundaries.
3. Define typed domain records for market, instrument, analysis, recommendation, position, backtest, report, and notification.
4. Add structured logging, health status, and user-visible unknown/error states.
5. Create the local UI-to-service API boundary and a minimal runnable shell.

Handoff prompt: Continue Phase 1 only. Inspect the current repository state, follow AGENTS.md, preserve the V0.33 visual reference, and keep source identifiers ASCII-only. Do not add broker or options functionality.

## Phase 2 - Market data and market analysis

6. Define provider adapter interfaces and source/freshness metadata.
7. Implement instrument and exchange-calendar registries for BIST and US equities.
8. Add normalized historical and latest market data access with coverage checks.
9. Build market regime, breadth, volatility, and benchmark analysis.
10. Expose a market-first analysis screen with timestamps, source, and data-quality status. Refresh market analysis every 15 minutes during the relevant market day and clearly show the last successful refresh.

Handoff prompt: Continue Phase 2 only. Verify source licensing and data freshness semantics. Refresh market analysis every 15 minutes during relevant market days; show last successful refresh, current data age, and stale-feed state. Compare intraday moves with prior closes, market breadth, sectors, volatility, and regime before updating recommendations. Show market-level findings before stock-level recommendations.

## Phase 3 - Sector and universe analysis

11. Define sector classification and mapping with provenance.
12. Calculate sector trend, relative strength, breadth, and risk summaries.
13. Build a full BIST equity universe ingestion and validation path.
14. Build a configurable US equity universe and symbol-resolution path.
15. Add searchable sector and universe ranking screens with explainable filters.

Handoff prompt: Continue Phase 3 only. Keep BIST and US market identity explicit while reusing shared analysis contracts.

## Phase 4 - Extensible analysis plugins

16. Define versioned plugin metadata, inputs, outputs, market support, and health contract.
17. Add fundamental analysis plugins and point-in-time financial data interfaces.
18. Add technical analysis plugins and shared indicator computation.
19. Add plugin registry, configuration, version history, and failure isolation.
20. Display per-plugin evidence, score contribution, missing inputs, and timestamps in the UI.

Handoff prompt: Continue Phase 4 only. Add plugins through the shared contract; do not fork the entire application per strategy.

## Phase 5 - Quant engine and recommendation scoring

21. Define factor definitions, normalization, universe-aware ranking, and provenance.
22. Implement quant scoring with explicit component contributions.
23. Add regime-aware eligibility, confidence calibration, data sufficiency rules, and recommendation refresh behavior for each 15-minute market-analysis cycle.
24. Record every candidate, veto, and decision with reproducible inputs.
25. Expose quant run status, coverage, metrics, lineage, and explanations in Quant Lab.

Handoff prompt: Continue Phase 5 only. Make all scores traceable to data snapshots and versioned methods.

## Phase 6 - Autonomous backtest and validation

26. Define autonomous research schedule and experiment policy.
27. Add durable job queue, worker lifecycle, progress, cancellation safety, and resume checkpoints.
28. Implement cost-aware equity backtests with time-correct data and portfolio constraints.
29. Add walk-forward/out-of-sample validation, drawdown, expectancy, and comparison reports.
30. Connect backtest results and failures to UI, quant evidence, and model registry.

Handoff prompt: Continue Phase 6 only. Backtests are autonomous; do not build manual test creation. Do not call demo results real research.

## Phase 7 - Recommendation cards and model portfolio

31. Define recommendation lifecycle, expiry, updates, invalidation, and immutable decision snapshot.
32. Produce entry range, stop, target levels, share quantity, capital amount, and sizing rationale.
33. Calculate expected return, risk, reward/risk, probability/horizon where evidence supports them.
34. Add complete fundamental, technical, quant, market, sector, and backtest evidence to recommendation details.
35. Maintain an isolated simulated model portfolio and show allocation/performance.

Handoff prompt: Continue Phase 7 only. Distinguish scenario return from probability-weighted expected return and label unsupported estimates unavailable.

## Phase 8 - Personal investment tracking and alerts

36. Add user-entered buy, add, partial sale, and full sale records without broker access.
37. Track average cost, realized/unrealized P&L, fees, and position history.
38. Compare personal positions with current recommendation and risk state.
39. Trigger take-profit, stop, invalidation, and stale-data notifications; refresh monitored market and position context on the 15-minute analysis cycle.
40. Keep the personal ledger independent from the model portfolio and recommendation archive.

Handoff prompt: Continue Phase 8 only. All personal transactions are user-entered records; no order action is available.

## Phase 9 - Reports, notifications, and operations

41. Generate daily, weekly, and monthly market/recommendation/portfolio reports.
42. Add report archive, previews, and delivery status.
43. Add notification inbox, read state, deduplication, and channel preferences.
44. Add system control room with actual service, worker, data, and queue telemetry.
45. Add local backup/restore procedure and Windows troubleshooting guide.

Handoff prompt: Continue Phase 9 only. Report and notification delivery must show actual success/failure and timestamps.

## Phase 10 - Integration and acceptance

46. Connect all screens to application services while retaining the accepted V0.33 design language.
47. Verify Windows bootstrap, restart behavior, local persistence, and graceful service failure.
48. Verify ASCII-only source and configuration naming.
49. Walk through the end-to-end market-to-recommendation-to-tracking workflow with visible evidence.
50. Close the phase with known limitations, reproducible run steps, and the next-chat handoff prompt.

Handoff prompt: Continue Phase 10 only. Confirm end-to-end UI behavior, runtime evidence, and known limitations before declaring completion.

## Market analysis cadence and decision policy\n\n- Schedule a market analysis refresh every 15 minutes during relevant exchange trading days. Use each market's own calendar and timezone; do not assume BIST and US sessions overlap.\n- Store scheduled time, actual run time, source timestamps, data age, coverage, run status, and failure reason. The UI must show the last successful analysis and must never present stale data as current.\n- Recompute market regime, benchmark moves, breadth, sector leadership, volatility, and relevant news/event context before recalculating stock candidates.\n- Compare intraday changes with prior closes and the broader market. A single prior-day decline followed by a sharp rise is context for analysis, not by itself a buy/sell rule.\n- When data is incomplete, delayed, or a scheduled run fails, label the analysis stale/partial and suppress or flag affected recommendations according to explicit data-quality rules. Do not silently reuse old outputs as fresh.\n- Keep the 15-minute cadence configurable by market and expose scheduler health, duration, missed runs, and next run in the Control and Market screens.\n\n## Non-goals

- Broker/account connectivity or order submission.
- US options and options analytics.
- Manual backtests.
- WSL2/Linux-only execution.
- Paid cloud jobs or production deployment.
- Claims of real financial performance from synthetic UI data.

## Completion rule

A task is complete only when the behavior works in the Windows application, the relevant UI reflects its state, and the evidence/limitations are documented. A checkbox, placeholder, mock value, or CI pass by itself is not completion.


## Current project state

- Repository: wolcady/M-Bot-Hisse-Quant-Windows, default branch main.
- The repository contains planning/bootstrap documentation only; no application runtime is implemented yet.
- Accepted design source remains in wolcady/Memobot-Hisse/design/v6/v0.33. Treat it as a read-only reference.
- Platform decision: Windows. WSL2 is not part of the runtime plan.
- Cadence decision: run an initial market analysis for each market day and refresh every 15 minutes while that market is open. Use the exchange calendar and timezone for each market. A failed or stale refresh must be visible and must not silently refresh recommendations from old data.
- Scope decision: BIST and US stocks only; no options, broker connection, or order submission. Backtest is autonomous only.

## Recommended next action

Start Phase 1 in this repository. First inspect the repository and current Windows environment, then establish a small runnable Windows application skeleton and typed domain/API contracts. Keep the V0.33 design reference unchanged. Do not implement market data or analysis logic before the Phase 1 foundation is agreed and runnable.

Suggested next-chat prompt:

> Continue M-Bot-Hisse-Quant-Windows Phase 1 from docs/MASTER-PLAN.md. The product is Windows-first and uses the accepted V0.33 design in wolcady/Memobot-Hisse/design/v6/v0.33 as a read-only reference. Inspect the current repo and environment, establish the Windows runtime baseline, package layout, configuration, typed domain/API contracts, logging/health states, and minimal runnable shell. Keep all source identifiers and filenames ASCII-only. No broker/order integration, US options, manual backtest, WSL2 requirement, paid cloud, or design edits. Work only on Phase 1; at its close, report evidence and prepare the next-chat prompt.


## Phase 1 progress record

Implemented in the repository:
- Python project metadata with no runtime dependencies.
- Windows PowerShell launcher.
- Minimal local HTTP service with root and health endpoints.
- Initial typed instrument, market, data-quality, and analysis-run contracts.
- README startup instructions.

Not yet verified:
- A native Windows Python 3.12 run. The current execution workspace is not a Windows host, so the Windows launcher and runtime behavior have not been executed here.
- The minimal service is not a UI and does not include persistence, market data, analysis, scheduling, or recommendations.

Next Phase 1 action: run the documented launcher on Windows, confirm the root and health endpoints, then add configuration validation and the UI/API integration boundary. Keep market data and analysis for Phase 2.


## Phase 1 progress record

Implemented in the repository:
- Python project metadata with no runtime dependencies.
- Windows PowerShell launcher and validated local-only host, port, and log-level configuration.
- Minimal local HTTP service with root, health, and versioned status endpoints.
- Initial typed instrument, market, data-quality, and analysis-run contracts.
- API boundary documentation and README startup instructions.

Not yet verified:
- A native Windows Python 3.12 run. The current execution workspace is not a Windows host, so the Windows launcher and runtime behavior have not been executed here.
- The service is a backend shell, not the V0.33 UI. It does not include persistence, market data, analysis, scheduling, or recommendations.

Next Phase 1 action: run the documented launcher on Windows, confirm the root, health, and status endpoints, then add UI/API integration scaffolding. Keep market data and analysis for Phase 2.
