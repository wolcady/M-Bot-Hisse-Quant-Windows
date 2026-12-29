# Local API boundary

Base URL: `http://127.0.0.1:8765`  
Current API version: `v1`  
Transport: local HTTP, JSON responses, UTF-8 content type.

## GET /

Serves the live UI host and polls `/health` for service, market-data and analysis states. No synthetic financial values are displayed. `/ui/demo.html` separately embeds the archived V0.33 prototype with an explicit demo label.

## GET /api

Returns service discovery links for the local shell.

## GET /health

Returns process health and explicit implementation states. A healthy process does not mean market data or analysis is available.

Example:

```json
{
  "api_version": "v1",
  "service": "m-bot-hisse-quant",
  "application_version": "0.1.0",
  "status": "ok",
  "market_data": "not_connected",
  "analysis": "not_implemented",
  "timestamp": "2026-12-29T12:00:00+00:00"
}
```

## GET /api/v1/status

Returns implemented and out-of-scope capabilities for the UI to render an honest empty state.

## Error shape

GET errors return JSON with `error` (stable code), `message` (safe text), and `request_id` (correlation ID). Unknown paths return 404 / `not_found`. Unexpected request failures before response headers return 500 / `internal_error`; details remain in server logs. Client disconnects are logged. A failed GET does not terminate the server. This boundary does not yet implement worker-level recovery or write endpoints.

## Domain contracts

The Phase 1 Python package defines typed records for instruments, data quality, analysis runs, recommendations, user-entered position events, autonomous backtest runs, reports, and notifications. These are domain contracts only; they do not imply that a data provider, analysis engine, persistence layer, or UI workflow is implemented.

Money and price values use decimal types in Python. Missing or unsupported recommendation values remain `null`; the application must not invent targets, stops, quantities, or return estimates.

## UI integration rules

- UI reads state through this versioned local API boundary.
- UI must not infer a connected feed from process health.
- Missing/unknown values remain explicitly unknown; no synthetic market values are returned.
- This API currently has no write endpoints and no persistence.
- No broker, order, options, market-analysis, or recommendation endpoint exists in Phase 1.

## Planned screen contracts

See UI-SCREEN-CONTRACTS.md. Screen endpoints are not implemented yet.
