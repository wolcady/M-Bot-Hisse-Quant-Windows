# DAT - Phase start

Date: 2026-12-30
FND and UIX accepted: 12/96 tasks.
DAT-001 in progress; no provider accepted.

## BIST candidates
- KAP: universe and issuer reference data.
- Borsa Istanbul: official bulletins, reference and delisting data.
- yfinance: historical and intraday OHLCV candidate; Yahoo documents 15-minute BIST delay.
- Is Yatirim: candidate for EOD cross-check.
- bist-radar and bist-trader: reference implementations only.

Sources:
https://www.borsaistanbul.com/en/data/equity-market-data
https://www.borsaistanbul.com/en/data/data-dissemination
https://borsaistanbul.com/sss/veri-dagitim-ve-endeks-lisanslama
https://uk.help.yahoo.com/kb/finance/data-availability-yahoo-finance-sln2310.html
https://github.com/ranaroussi/yfinance
https://github.com/mrtndy/bist-radar
https://github.com/eermis1/bist-trader

## Acceptance gates
Verify source terms and automated/non-display usage entitlement before operational collection. No paid dependency without approval. Separate library license from data rights.
Discover full equity universe independently of price availability. Track exclusions, missing symbols, delistings and symbol changes; do not silently shrink universe.
Benchmark native Windows Python 3.12 compatibility, daily and intraday coverage, source timestamps, delay, batch duration, retries, rate limits and corporate-action semantics.
Cross-check sampled prices against an independent authorized reference. Preserve raw and adjusted series separately.
Record measured coverage denominator and failures. A 15-minute polling schedule is not real-time data. No stale-data recommendations.
No live benchmark performed yet. No dependency installed or provider connected. Next: inspect candidate implementations and establish authorized benchmark inputs.
