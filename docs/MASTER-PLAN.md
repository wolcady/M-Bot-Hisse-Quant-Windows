# M-Bot-Hisse-Quant Windows Master Plan V1.0

Approved 2026-12-29. 16 phases, 96 tasks. Repository wolcady/M-Bot-Hisse-Quant-Windows, main.
Native Windows 10/11, Python 3.12, PowerShell; zero-cost target; BIST full equity universe and eligible US equities; no options, broker connection, order submission, manual backtests, WSL2 or paid cloud. Preserve accepted V0.33 archive unchanged.

## Decision flow
Data quality -> market and sector regime -> fundamental eligibility (9 modules) -> technical signals (16 strategies, eligible stocks ONLY) -> news/event risk -> quant ranking and risk -> recommendation or no trade -> separate BIST/US simulated portfolios -> reports and notifications.
A failed or unknown fundamental gate must not enter new-entry technical scanning. Record exclusions and reasons. Existing model and personal positions remain monitored for exits and risk regardless of gate status. Research may evaluate historical signals subject to point-in-time eligibility; never bypass the live gate.
Initial daily market run and 15-minute session refresh per exchange calendar/timezone. Record source timestamps, age, coverage, scheduled/actual runs, missed runs and failures. Reassess active recommendations and positions; do not rerun full backtests every cycle. Stale or incomplete data suppresses or flags affected decisions.

## Analysis candidates
Fundamental: Value, Profitability, Growth, Financial Health, Cash Flow, Earnings Quality, Relative Valuation, Shareholder Return, Financial Strength (including appropriate Piotroski/financial distress models). Sector-specific rules, point-in-time data, normalized scores, missingness and evidence.
Technical: Supertrend, EMA Crossover, MACD Momentum, ADX+DMI, Ichimoku, Fibonacci Retracement, RSI Reversal, Bollinger Mean Reversion, Donchian Breakout, Support Resistance Breakout, Volume Breakout, VWAP Reclaim, Keltner Channel, Bollinger Squeeze, Relative Strength Momentum, Z-Score Mean Reversion. Independent versioned plugins, shared indicators, entry/exit rules, regime eligibility. One qualifying strategy may suffice; correlated signals are not independent evidence. Exact lists and thresholds remain subject to validation.
Quant: factor IC, correlations, ranking, calibrated probabilities, net expected returns, regime performance and sizing. Optimize bounded technical parameters and fundamental weights using chronological training/validation, locked OOS, costs, sample sufficiency, stability and multiple-testing controls. Champion-challenger, shadow testing, versioned automatic promotion only after acceptance gates, rollback and drift/decay monitoring. No uncontrolled code rewriting or guaranteed improvement.
Backtest: autonomous research worker, initial history, closing outcome updates, overnight/weekend research, decay-triggered revalidation. Point-in-time universe and fundamentals, corporate actions, realistic fills, costs, liquidity, no lookahead/survivorship bias. Metrics: win rate, profit factor, Sharpe, Sortino, max drawdown, expectancy, holding period, target hit rate, MAE/MFE, regime performance, parameter stability. Preserve untouched test evidence.
Recommendations: entry range, targets, stop, expected sessions, risk, reward/risk, target return vs net expected return, calibrated probability if supported, quantity and capital based on configurable risk budget, source time, model version, evidence and expiry. Unsupported estimates remain unknown. No forced daily buy.
Portfolio: separate BIST TRY and US USD model portfolios, realistic simulated fills, configurable capital, sector and instrument limits, correlation, dynamic cash/risk budgets, benchmark comparison. Track every recommendation outcome separately from selected holdings. Personal ledger is independent, manual buys/adds/partial/full sales, fees and alerts.
Approved enhancements: No Trade, Strategy Decay Detection, Shadow Testing, Factor Attribution, Strategy Attribution, Dynamic Risk Budget, Data Freshness Gate, Recommendation Audit, Model Rollback, Benchmark Comparison, Signal Deduplication, Portfolio Correlation.

## Engineering
PyPA src layout, modular monolith, separate heavy workers, ASCII source identifiers and files, localized UI text separate. Target 200-400 lines/module, review at 500, documented approval above 800. app.py composition root. See PYTHON-ENGINEERING-STRUCTURE.md. Preserve working code; one CI, real Windows and UI evidence, no fake data. Replace demo values screen by screen; unconnected fields explicitly unknown. GitHub-first, clean main, phase-end evidence and detailed next-chat prompt, local pull/test when needed. No unnecessary dependencies.
Candidate repositories (not accepted until Windows/license/benchmark checks): Polars, DuckDB, NumPy, SciPy, Statsmodels, scikit-learn, Optuna, LightGBM, Qlib, VectorBT, NautilusTrader, Riskfolio-Lib, QuantStats, pandas-ta-classic, Pandera, APScheduler, Ruff, Import Linter, Lightweight Charts. Choose one primary backtest engine unless justified. CPU-first, GPU only where measured useful; prioritize UI/data/risk over research.
Data constraints: BIST licensed vendor access and historical coverage must be verified; Alpaca IEX is single venue, SIP entitlement/delay must be explicit; exchange_calendars candidate for XIST and US calendars. Do not imply free full-market coverage. US universe eligibility remains to be specified.

## Tasks
### 1. FND - Windows and Python foundation
- FND-001: Windows and Python 3.12
- FND-002: Modular package architecture
- FND-003: Dependency locking and virtual environment
- FND-004: Ruff and architecture checks
- FND-005: API contracts and error handling
- FND-006: Single CI and Windows startup verification

### 2. UIX - UI integration
- UIX-001: V0.33 archive integrity
- UIX-002: Local UI server
- UIX-003: API connection layer
- UIX-004: Demo and real data separation
- UIX-005: Screen-level data contracts
- UIX-006: Windows browser and interaction verification

### 3. DAT - Financial data
- DAT-001: BIST full universe and price providers
- DAT-002: US universe and price providers
- DAT-003: KAP and SEC financials
- DAT-004: Macro index and sector data
- DAT-005: DuckDB and Parquet storage evaluation
- DAT-006: Data quality freshness and corporate actions

### 4. MKT - Market and sector
- MKT-001: Exchange calendars
- MKT-002: Index trend and volatility
- MKT-003: Breadth and liquidity
- MKT-004: Regime classification
- MKT-005: Sector rotation and relative strength
- MKT-006: 15-minute scheduler and UI

### 5. FUN - Fundamental analysis
- FUN-001: Plugin contracts
- FUN-002: Value and relative valuation
- FUN-003: Profitability and growth
- FUN-004: Financial health and cash flow
- FUN-005: Earnings quality shareholder return and financial strength
- FUN-006: Sector weights mandatory eligibility gate and UI

### 6. TEC - Technical strategies
- TEC-001: Strategy contracts and shared indicators
- TEC-002: Five trend and momentum strategies
- TEC-003: Three pullback and reversal strategies
- TEC-004: Four breakout and volume strategies
- TEC-005: Four volatility and statistical strategies
- TEC-006: Signal deduplication parameters and UI

### 7. NWS - News and events
- NWS-001: Source adapters
- NWS-002: KAP and SEC event classification
- NWS-003: Instrument and sector mapping
- NWS-004: Sentiment and materiality
- NWS-005: Risk veto and event calendar
- NWS-006: News UI

### 8. QNT - Quant research
- QNT-001: Repository benchmark and selection
- QNT-002: Factor normalization and ranking
- QNT-003: Factor correlation and IC
- QNT-004: Return and probability models
- QNT-005: Regime-conditioned performance
- QNT-006: Quant Lab and attribution

### 9. BKT - Autonomous backtest
- BKT-001: Engine benchmark and selection
- BKT-002: Historical simulation
- BKT-003: Costs slippage and liquidity
- BKT-004: Walk-forward OOS and leakage checks
- BKT-005: Performance and holding-period statistics
- BKT-006: Autonomous worker and UI

### 10. OPT - Learning and optimization
- OPT-001: Optuna and alternatives
- OPT-002: Technical parameter research
- OPT-003: Fundamental weight research
- OPT-004: Regime-specific profiles
- OPT-005: Champion-challenger and shadow testing
- OPT-006: Versioning rollback decay detection and UI

### 11. REC - Recommendations
- REC-001: Decision fusion and no-trade policy
- REC-002: Entry target and stop
- REC-003: Expected return and probability
- REC-004: Holding period and sizing
- REC-005: Lifecycle and audit ledger
- REC-006: Cards and Superboard

### 12. MPT - Model portfolios
- MPT-001: Separate BIST and US ledgers
- MPT-002: Candidate selection
- MPT-003: Risk budgets and correlation
- MPT-004: Simulated fills and costs
- MPT-005: Exit rebalancing and performance
- MPT-006: UI and benchmark comparison

### 13. PPT - Personal portfolio
- PPT-001: Manual buys and sells
- PPT-002: Adds and partial sales
- PPT-003: Cost and P&L
- PPT-004: Position reassessment
- PPT-005: Target stop and risk alerts
- PPT-006: UI and ledger validation

### 14. COM - Reports and notifications
- COM-001: Daily market reports
- COM-002: Recommendation and portfolio reports
- COM-003: Quant and backtest reports
- COM-004: HTML/PDF archive
- COM-005: Email and optional Slack
- COM-006: Inbox and deduplication

### 15. OPS - Operations
- OPS-001: Worker priorities
- OPS-002: CPU RAM disk optimization
- OPS-003: Windows startup and recovery
- OPS-004: Control Room telemetry
- OPS-005: Backup and restore
- OPS-006: Soak testing and failure isolation

### 16. FIN - Final acceptance
- FIN-001: All screens connected
- FIN-002: Remove runtime demo values
- FIN-003: BIST end-to-end
- FIN-004: US end-to-end
- FIN-005: Learning and portfolio validation
- FIN-006: Operational observation and acceptance

## Migration and current state
Previous 10-phase plan superseded, preserved in Git history. Existing Windows launcher, domain imports and API endpoints user-verified. User confirmed V0.33 UI opens before latest modular refactor. HTTP handler/server split and Ruff configuration committed; latest Windows regression and stop/restart status verification pending. FND and UIX partially evidenced, not blanket-complete under expanded plan. Resume FND/UIX remaining checks and screen contracts before DAT. No provider connected. Do not mark tasks done without evidence.
