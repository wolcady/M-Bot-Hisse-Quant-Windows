# Fundamental plugin extension guide

Purpose: determine investment eligibility and quality before new-entry technical scanning. Nine initial candidates: Value, Profitability, Growth, Financial Health, Cash Flow, Earnings Quality, Relative Valuation, Shareholder Return, Financial Strength.

## Fundamental-specific contract requirements
- Use point-in-time financial statements, publication timestamps, reporting periods, currency and restatement provenance; no future information.
- Define formula, units, direction, normalization, sector applicability, minimum coverage, missing-data policy and bounded weight/threshold parameters.
- Use sector-appropriate metrics (banks are not industrial companies). Avoid double counting correlated factors.
- Return raw metrics, normalized 0-100 score when supported, coverage, reason codes and evidence. The aggregate gate owns PASS/FAIL/UNKNOWN; only PASS permits new-entry technical scanning.
- Existing positions remain monitored even if eligibility fails. Optimization must not bypass hard data/risk gates.
- Test known financial examples, zero denominators, negative earnings, missing periods, sector differences and publication-time leakage.
- Evaluate factor IC, stability, incremental contribution and net downstream performance; do not optimize on locked OOS.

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
