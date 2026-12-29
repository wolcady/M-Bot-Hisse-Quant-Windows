# Local API boundary

Base URL: `http://127.0.0.1:8765`  
Current API version: `v1`  
Transport: local HTTP, JSON responses, UTF-8 content type.

## GET /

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

Unknown paths return HTTP 404 with `{"error":"not_found"}`.

## UI integration rules

- UI reads state through this versioned local API boundary.
- UI must not infer a connected feed from process health.
- Missing/unknown values remain explicitly unknown; no synthetic market values are returned.
- This API currently has no write endpoints and no persistence.
- No broker, order, options, market-analysis, or recommendation endpoint exists in Phase 1.
