# Technical strategy extension guide

Purpose: identify entry and exit opportunities for fundamentally eligible stocks. Initial candidates: Supertrend, EMA Crossover, MACD Momentum, ADX+DMI, Ichimoku, Fibonacci Retracement, RSI Reversal, Bollinger Mean Reversion, Donchian Breakout, Support Resistance Breakout, Volume Breakout, VWAP Reclaim, Keltner Channel, Bollinger Squeeze, Relative Strength Momentum, Z-Score Mean Reversion.

## Technical-specific contract requirements
- New-entry scanning requires fundamental PASS. Existing position risk/exit monitoring is independent.
- Declare timeframe, warm-up bars, OHLCV requirements, adjustment policy, supported regimes and parameter search bounds.
- Specify exact entry/exit conditions, signal timestamp, earliest executable bar, invalidation, stop/target logic and holding horizon assumptions.
- Return BUY/NO_SIGNAL/UNKNOWN or appropriate exit evidence, score, price levels if supported, chart evidence and reason codes. Do not fabricate probabilities or expected returns.
- Reuse shared indicators; avoid counting correlated signals as independent confirmation. Multiple strategies may signal one stock; recommendation engine deduplicates.
- Test warm-up, missing bars, gaps, flat prices, zero volume, corporate actions and lookahead. For Fibonacci use only pivots confirmed by decision time.
- Backtest with realistic next executable prices, costs, slippage, liquidity and ambiguous intrabar stop/target handling. Measure net expectancy, drawdown, sample size, regime performance and parameter stability.
- Quant may optimize bounded parameters, never rewrite strategy source autonomously.

## Extension workflow
1. Check MASTER-PLAN.md and existing plugins; avoid duplicate logic.
2. Create a focused ASCII-named module, with stable ID, version, description, supported markets, required inputs and bounded typed parameters.
3. Use shared domain contracts and indicator/data services; no direct provider, UI, database or broker calls.
4. Register through the versioned registry, not a new hard-coded branch in the main engine.
5. Return structured evidence, score, status, confidence, source timestamps, missing inputs, parameter version and explanation. Unknown is not zero.
6. Add focused deterministic tests, missing/stale input tests and integration evidence. Benchmark any new dependency on native Windows and record license and decision.
7. Expose metadata and evidence through API/UI without changing the approved design.
8. Validate with chronological research, costs where relevant, walk-forward and independent OOS. New versions remain challengers until acceptance and shadow testing; retain rollback.
9. Record task, results and limitations in GitHub. Keep modules focused (200-400 lines target, review at 500, approval above 800).

## Status
This is a design guide, not an implemented plugin API. Exact signatures, registry and schemas will be finalized in the relevant phase. Update this guide when those contracts are implemented; do not invent imports or claim validation.
