"""Measure bounded index and macro data access."""

import json
import time

import borsapy as bp


def main():
    results = []
    probes = [
        ("indices", lambda: bp.indices(detailed=True)),
        ("XU100_daily", lambda: bp.Index("XU100").history(period="1mo", interval="1d")),
        ("XU100_intraday", lambda: bp.Index("XU100").history(period="5d", interval="15m")),
        ("USDTRY", lambda: bp.FX("USDTRY").history(period="1mo")),
        ("policy_rate", bp.policy_rate),
        ("economic_calendar", lambda: bp.economic_calendar(period="1w", country="TR")),
    ]
    for name, call in probes:
        started = time.perf_counter()
        row = {"probe": name}
        try:
            value = call()
            if hasattr(value, "columns"):
                row.update(
                    status="empty" if value.empty else "ok",
                    rows=len(value),
                    columns=list(map(str, value.columns)),
                    missing=value.isna().sum().to_dict(),
                    sample=json.loads(
                        value.tail(3).reset_index().to_json(orient="records", date_format="iso")
                    ),
                )
            elif isinstance(value, list):
                row.update(status="ok" if value else "empty", rows=len(value), sample=value[:5])
            else:
                row.update(status="ok" if value is not None else "empty", value=value)
        except Exception as exc:
            row.update(status="error", type=type(exc).__name__, message=str(exc))
        row["elapsed_seconds"] = round(time.perf_counter() - started, 3)
        results.append(row)
        time.sleep(1)
    print(json.dumps(results, indent=2, ensure_ascii=True, default=str))


if __name__ == "__main__":
    main()
