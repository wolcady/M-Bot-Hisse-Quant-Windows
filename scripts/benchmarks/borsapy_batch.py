"""Measure bounded batch retrieval without aggressive concurrency."""

import json
import time

import borsapy as bp


def main():
    symbols = ["THYAO", "ASELS", "AKBNK", "ACSEL", "ADEL", "EREGL", "TUPRS", "SISE"]
    results = []
    probes = [
        ("batch", lambda: bp.download(symbols, period="5d", interval="15m", progress=False)),
        ("fx_usd", lambda: bp.FX("USD").history(period="1mo")),
    ]
    for name, call in probes:
        started = time.perf_counter()
        row = {"probe": name}
        try:
            frame = call()
            row.update(
                status="empty" if frame.empty else "ok",
                shape=list(frame.shape),
                columns=[str(col) for col in frame.columns],
                non_null=frame.count().tolist(),
                first=str(frame.index.min()),
                last=str(frame.index.max()),
                duplicate_timestamps=int(frame.index.duplicated().sum()),
            )
        except Exception as exc:
            row.update(status="error", type=type(exc).__name__, message=str(exc))
        row["elapsed_seconds"] = round(time.perf_counter() - started, 3)
        results.append(row)
        time.sleep(1)
    print(json.dumps(results, indent=2, ensure_ascii=True, default=str))


if __name__ == "__main__":
    main()
