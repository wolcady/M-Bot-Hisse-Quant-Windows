"""Probe historical depth using a bounded single-symbol sample."""

import json
import time

import borsapy as bp


def main():
    results = []
    ticker = bp.Ticker("THYAO")
    for period, interval in (
        ("1mo", "15m"),
        ("3mo", "15m"),
        ("1y", "15m"),
        ("1y", "1d"),
        ("5y", "1d"),
        ("max", "1d"),
    ):
        started = time.perf_counter()
        row = {"symbol": "THYAO", "period": period, "interval": interval}
        try:
            frame = ticker.history(period=period, interval=interval, adjust=False)
            row.update(
                status="empty" if frame.empty else "ok",
                rows=len(frame),
                first=str(frame.index.min()),
                last=str(frame.index.max()),
                timezone=str(getattr(frame.index, "tz", None)),
                duplicates=int(frame.index.duplicated().sum()),
                missing=frame.isna().sum().to_dict(),
            )
            if interval == "15m" and not frame.empty:
                counts = frame.groupby(frame.index.date).size()
                row["sessions"] = len(counts)
                row["bars_per_session_distribution"] = counts.value_counts().to_dict()
                row["first_session_times"] = [
                    str(value) for value in frame.index[frame.index.date == counts.index[0]]
                ]
        except Exception as exc:
            row.update(status="error", type=type(exc).__name__, message=str(exc))
        row["elapsed_seconds"] = round(time.perf_counter() - started, 3)
        results.append(row)
        time.sleep(1)
    print(json.dumps(results, indent=2, ensure_ascii=True, default=str))


if __name__ == "__main__":
    main()
