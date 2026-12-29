# BorsaPy benchmark evidence

Test 1: PASS (user-supplied local output, 2026-12-30).
Windows 11, Python 3.12.10, BorsaPy 0.15.2, Apache-2.0 package metadata.
Public signatures discovered: companies, download, Ticker.history, financial statement methods, indices, economic_calendar, EVDS functions.
No network data verified. Data rights and upstream providers remain pending. No runtime dependency accepted.
Test 2: company universe probe prepared; results pending. Row count alone does not establish full BIST coverage.

Test 2: PASS for company list retrieval (user local output). 799 rows, ticker/name/city, zero missing fields and duplicate full rows, 0.793 seconds. Nonfatal openpyxl default-style warning. Unique ticker count, active listing status and independent coverage not verified. Test 3: five-symbol 15m sample prepared; pending.

Test 3: PASS for sampled 15m retrieval, user local output. THYAO, ASELS, AKBNK, ACSEL, ADEL: 165 rows each, 825 total, 2026-12-23 09:45 to 2026-12-29 17:45 Europe/Istanbul. All five OHLCV columns present, no nulls or duplicate timestamps, sorted. Request times 5.107, 1.139, 0.609, 0.320, 0.362 seconds; sum 7.537 seconds excluding sleeps. Session boundary semantics, actual delay, price accuracy, upstream rights and full coverage remain unverified. Test 4 historical depth probe prepared.
