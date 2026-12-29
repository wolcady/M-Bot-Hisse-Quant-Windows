# Data source evaluation register

All decisions pending measured evidence and applicable data usage rights.

| Order | Source | Status | Scope |
| --- | --- | --- | --- |
| 1 | BorsaPy | PROBE | Universe, prices, financials, macro |
| 2 | Yahoo Finance | PENDING | Price integration target |
| 3 | Is Yatirim | PENDING | Financial and price integration target |
| 4 | Borsa Istanbul | PENDING | Official bulletins |
| 5 | TradingView | PENDING | Current supported functions and rights only |
| 6 | Google Finance | PENDING | Alternative price access |
| 7 | Burkut API | PENDING | Limited backup |
| 8 | Osmanli Yatirim | PENDING | Email bulletin parsing |
| 9 | TCMB EVDS | PENDING | Macro |
| 10 | Investing.com | PENDING | Calendar and reference |

Direct KAP integration excluded by user. Review DAT-003 scope accordingly.
15-minute delayed BIST data acceptable, with explicit source timestamps.
Build session-aware aggregation from 15m to 30m, 60m, 4h, daily, weekly and monthly; historical daily backfill separately where needed.
Use isolated benchmark environments; no runtime dependency acceptance yet.
First probe: installed BorsaPy version and public signatures, no live data calls.
