"""Inspect the company universe returned by BorsaPy."""

import json
import time

import borsapy as bp


def main():
    started = time.perf_counter()
    try:
        frame = bp.companies()
        report = {
            "status": "ok" if not frame.empty else "empty",
            "rows": len(frame),
            "columns": list(map(str, frame.columns)),
            "duplicate_rows": int(frame.duplicated().sum()),
            "missing_by_column": frame.isna().sum().to_dict(),
            "sample": json.loads(frame.head(10).to_json(orient="records")),
        }
    except Exception as exc:
        report = {"status": "error", "type": type(exc).__name__, "message": str(exc)}
    report["elapsed_seconds"] = round(time.perf_counter() - started, 3)
    print(json.dumps(report, indent=2, ensure_ascii=True, default=str))


if __name__ == "__main__":
    main()
