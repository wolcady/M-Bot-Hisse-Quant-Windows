# UI screen contracts - v1

These are planned read contracts, not implemented financial endpoints. Existing /health and /api/v1/status remain authoritative for service state.

## Shared envelope

GET /api/v1/screens/{screen_id} (planned). Fields: schema_version (v1), screen_id, status (not_implemented, unavailable, loading is client-only, ready, partial, stale, error), generated_at (UTC ISO 8601), source_as_of (UTC or null), coverage (object or null), data (object or null), reason (stable code or null). No invented financial values. A ready empty collection differs from unavailable null. Money and prices use decimal strings with currency; percentages use percentage points; quantities use decimal strings. Market identifiers BIST and US_EQUITY; instrument identity includes market and symbol. Source timestamps are distinct from generation time. No recommendation or position action is implied by a read contract.

| Screen ID | First owning phase | Planned data fields |
| --- | --- | --- |
| overview | MKT | market summaries, active recommendation counts, portfolio summaries |
| market | MKT | index returns, breadth, volatility, regime, refresh status |
| sector | MKT | sector returns, relative strength, rotation |
| scanner | FUN | instrument eligibility, fundamental score, technical signals, exclusion reasons |
| stock-analysis | FUN | instrument, financial metrics, technical signals, news, factor evidence |
| news | NWS | events, source, publication time, materiality, veto |
| quant | QNT | factor metrics, model versions, attribution, candidate ranking |
| backtest | BKT | autonomous runs, progress, OOS metrics, rejection reasons |
| recommendations | REC | entry range, target, stop, horizon, probability, expected net return, sizing, rationale |
| model-portfolio | MPT | market-specific ledger, positions, cash, benchmark, performance |
| personal-portfolio | PPT | manual position events, cost basis, P&L, alerts |
| reports | COM | report metadata, archive references, delivery status |
| notifications | COM | notification ID, priority, category, read state |
| settings | OPS | configuration metadata, worker status, schedules, dependency status |

## Cross-screen rules

- Display stale and partial states explicitly; do not treat them as fresh.
- Fundamental FAIL and UNKNOWN cannot generate new-entry technical candidates; existing positions still receive risk monitoring.
- Recommendation target return is distinct from expected net return and calibrated probability; unsupported estimates are null.
- Model portfolios are separate by market and currency; personal ledger is independent.
- Backtest is read-only monitoring; no manual run controls or broker orders.
- Plugin metadata and versioned structured outputs drive future screen rendering.
- Pagination, filters, precise payload schemas and write contracts are defined by owning phases before implementation.
- Archive demo remains separate. No synthetic data is used as live data.
