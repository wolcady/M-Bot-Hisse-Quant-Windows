# UIX - Phase handoff

Repository: wolcady/M-Bot-Hisse-Quant-Windows
Branch: main
Master Plan: V1.0, 16 phases, 96 tasks.
FND accepted: 6/96 tasks. Read docs/phases/FND-CLOSE.md.
Before work verify HEAD and latest CI; read AGENTS.md, docs/MASTER-PLAN.md, docs/PYTHON-ENGINEERING-STRUCTURE.md, docs/API-CONTRACT.md, docs/WINDOWS-SETUP.md, both strategy README files and UI source manifest.

UIX-001 verify V0.33 archive against original wolcady/Memobot-Hisse main design/v6/v0.33; compare hashes and record actual evidence. Original is read-only.
UIX-002 verify local static server and assets.
UIX-003 modular API connection layer with explicit error, loading, unavailable and freshness states.
UIX-004 separate archived demo from runtime data; never present synthetic values as live. Preserve approved visual design.
UIX-005 define screen-level contracts for overview, market, sector, scanner, stock analysis, news, quant, autonomous backtest, recommendations, model portfolio, personal investments, reports, notifications, settings/system.
UIX-006 verify native Windows browser interactions and API states; request local test when useful.

Native Windows Python 3.12, no WSL2, no paid runtime, no options or broker orders, no manual backtest. BIST full universe and eligible US equities. Fundamental PASS required before new-entry technical analysis; market refresh every 15 minutes in exchange sessions. Separate BIST/US model portfolios and personal ledger. Preserve 9 fundamental and 16 technical plugin candidates and all approved enhancements.
Use modular src layout, ASCII source, Turkish localization separate, target 200-400 lines, review at 500, approval above 800. One CI, preflight lint/format/tests where available, group changes logically, verify actual results. No fake data or evidence. No premature data provider work. Record open risks and local tasks. Keep main pull-ready. At UIX close prepare detailed next-chat handoff for DAT.
