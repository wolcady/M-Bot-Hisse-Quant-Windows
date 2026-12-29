"""Measure a small BIST intraday sample."""

import json
import time

import borsapy as bp


def main():
    results = []
    for symbol in ("THYAO", "ASELS", "AKBNK", "ACSEL", "ADEL"):
        started = time.perf_counter()
        row = {"symbol": symbol, "interval": "15m"}
        try:
            frame = bp.Ticker(symbol).history(period="5d", interval="15m", adjust=False)
            required = ["Open", "High", "Low", "Close", "Volume"]
            row.update(
                status="empty" if frame.empty else "ok",
                rows=len(frame),
                columns=list(map(str, frame.columns)),
                first=str(frame.index.min()),
                last=str(frame.index.max()),
                timezone=str(getattr(frame.index, "tz", None)),
                duplicate_timestamps=int(frame.index.duplicated().sum()),
                sorted=bool(frame.index.is_monotonic_increasing),
                missing_columns=[col for col in required if col not in frame],
                missing_by_column=frame.isna().sum().to_dict(),
                sample=json.loads(
                    frame.tail(3).reset_index().to_json(orient="records", date_format="iso")
                ),
            )
        except Exception as exc:
            row.update(status="error", type=type(exc).__name__, message=str(exc))
        row["elapsed_seconds"] = round(time.perf_counter() - started, 3)
        results.append(row)
        time.sleep(1)
    print(json.dumps(results, indent=2, ensure_ascii=True, default=str))


if __name__ == "__main__":
    main()
