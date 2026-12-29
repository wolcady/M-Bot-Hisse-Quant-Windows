"""Measure a bounded 50-symbol sample in small batches."""

import json
import time

import borsapy as bp


def main():
    symbols = sorted(set(bp.companies()["ticker"].dropna().astype(str)))
    sample = symbols[::max(1, len(symbols) // 50)][:50]
    results = []
    started = time.perf_counter()
    for offset in range(0, len(sample), 10):
        batch = sample[offset : offset + 10]
        tick = time.perf_counter()
        row = {"requested": batch}
        try:
            frame = bp.download(batch, period="5d", interval="15m", progress=False)
            complete = {}
            for symbol in batch:
                keys = [(field, symbol) for field in ("Open", "High", "Low", "Close", "Volume")]
                complete[symbol] = (
                    int(frame[keys].dropna().shape[0])
                    if all(key in frame.columns for key in keys)
                    else 0
                )
            row.update(status="ok", complete_bars=complete, rows=len(frame))
        except Exception as exc:
            row.update(status="error", type=type(exc).__name__, message=str(exc))
        row["elapsed_seconds"] = round(time.perf_counter() - tick, 3)
        results.append(row)
        if row["status"] == "error":
            break
        time.sleep(2)
    print(
        json.dumps(
            {
                "unique_company_tickers": len(symbols),
                "sample_size": len(sample),
                "elapsed_seconds": round(time.perf_counter() - started, 3),
                "batches": results,
            },
            indent=2,
            ensure_ascii=True,
        )
    )


if __name__ == "__main__":
    main()
