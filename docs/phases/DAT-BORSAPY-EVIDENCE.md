# BorsaPy benchmark evidence

Test 1: PASS (user-supplied local output, 2026-12-30).
Windows 11, Python 3.12.10, BorsaPy 0.15.2, Apache-2.0 package metadata.
Public signatures discovered: companies, download, Ticker.history, financial statement methods, indices, economic_calendar, EVDS functions.
No network data verified. Data rights and upstream providers remain pending. No runtime dependency accepted.
Test 2: company universe probe prepared; results pending. Row count alone does not establish full BIST coverage.

Test 2: PASS for company list retrieval (user local output). 799 rows, ticker/name/city, zero missing fields and duplicate full rows, 0.793 seconds. Nonfatal openpyxl default-style warning. Unique ticker count, active listing status and independent coverage not verified. Test 3: five-symbol 15m sample prepared; pending.

Test 3: PASS for sampled 15m retrieval, user local output. THYAO, ASELS, AKBNK, ACSEL, ADEL: 165 rows each, 825 total, 2026-12-23 09:45 to 2026-12-29 17:45 Europe/Istanbul. All five OHLCV columns present, no nulls or duplicate timestamps, sorted. Request times 5.107, 1.139, 0.609, 0.320, 0.362 seconds; sum 7.537 seconds excluding sleeps. Session boundary semantics, actual delay, price accuracy, upstream rights and full coverage remain unverified. Test 4 historical depth probe prepared.

Test 4: LIMITED for historical depth (user local output). THYAO 15m 1mo: 726 rows, 22 sessions x 33 bars, 2.250s, no missing fields or duplicate timestamps. 3mo and 1y rejected by library with stated 59-day limit; exact maximum not tested. Daily 1y: 251 rows, 1.356s, no missing; 5y: 1252 rows, 6.379s, one missing each Open/High/Low/Volume; max: 6679 rows from 2000-05-10 to 2026-12-29, 14.478s, 116 missing each Open/High/Low/Volume, no missing Close. Joint missingness and accuracy unverified. No duplicates in successful samples. Preserve intraday archive and separate daily backfill; no fabricated fills. Test 5 financial statements prepared.

Test 5: LIMITED (user local output). Eight of nine requests successful, eight quarters 2024Q4-2026Q3. THYAO and ASELS each 70x8 balance, 43x8 income, 34x8 cashflow; AKBNK 130x8 balance, 62x8 income, cashflow DataNotAvailableError. Total 3888 cells, eight nulls in industrial income statements. Cumulative flow semantics, units, inflation adjustment, publication timestamps, restatements and upstream rights require verification. Sector-specific mapping required. Test 6 macro/index probe prepared; FX/index signatures and country filter exploratory.

Test 6: LIMITED (user local output). 33 indices; reported XUTUM count 575 vs companies rows 799; membership reconciliation pending. XU100 daily 22 complete OHLCV rows in 1.759s; 15m 165 rows in 0.125s, all volume missing. USDTRY unsupported; USD exploratory retry prepared. Policy rate returned 36.0 (unverified); calendar six events, all actual/forecast null, one previous null. Test 7 bounded eight-symbol batch prepared. Previous formatting CI fix 04c8650 user-confirmed green; new CI pending.

Test 7A: PASS (user local output). Eight symbols, 165 rows x 40 columns, all 6600 cells non-null, 1320 complete symbol-bars, no duplicate timestamps, 2.059s. FX USD returned 22 complete OHLC rows in 0.513s; timezone naive, semantics pending. Test 7B: bounded 50-company sample in batches of ten, two-second pauses; not a verified active universe. CI pending verification.

Test 7B: LIMITED (user local output). 799 unique company tickers; 50 sampled, five successful request groups, 30.863s including pauses. 28 symbols with 165 complete bars, eight with partial bars, 14 with zero complete bars. Group times 3.785, 4.806, 4.188, 4.082, 4.001s. Active membership and missingness causes unverified. Nonfatal openpyxl style warning. XUTUM membership discovery probe prepared before further scaling. CI pending.
