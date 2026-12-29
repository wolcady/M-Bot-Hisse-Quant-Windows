"""Inspect bounded financial statement samples across sectors."""

import json
import time

import borsapy as bp


def main():
    results = []
    for symbol in ("THYAO", "AKBNK", "ASELS"):
        ticker = bp.Ticker(symbol)
        for method in ("get_balance_sheet", "get_income_stmt", "get_cashflow"):
            started = time.perf_counter()
            row = {"symbol": symbol, "method": method}
            try:
                frame = getattr(ticker, method)(quarterly=True, last_n=8)
                row.update(
                    status="empty" if frame.empty else "ok",
                    shape=list(frame.shape),
                    columns=list(map(str, frame.columns)),
                    index_sample=list(map(str, frame.index[:12])),
                    missing_cells=int(frame.isna().sum().sum()),
                    sample=frame.iloc[:5, :4].to_string(),
                )
            except Exception as exc:
                row.update(status="error", type=type(exc).__name__, message=str(exc))
            row["elapsed_seconds"] = round(time.perf_counter() - started, 3)
            results.append(row)
            time.sleep(1)
    print(json.dumps(results, indent=2, ensure_ascii=True, default=str))


if __name__ == "__main__":
    main()
