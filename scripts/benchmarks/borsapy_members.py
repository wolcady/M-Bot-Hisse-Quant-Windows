"""Inspect index membership before expanding the benchmark."""

import json

import borsapy as bp


def main():
    index = bp.Index("XUTUM")
    result = {"public_attributes": [name for name in dir(index) if not name.startswith("_")]}
    for name in ("components", "constituents", "members"):
        if name not in result["public_attributes"]:
            continue
        try:
            value = getattr(index, name)
            if callable(value):
                value = value()
            if hasattr(value, "columns"):
                result[name] = {
                    "rows": len(value),
                    "columns": list(map(str, value.columns)),
                    "sample": value.head(10).to_string(),
                }
            else:
                result[name] = {"type": type(value).__name__, "value": value}
        except Exception as exc:
            result[name] = {"error": type(exc).__name__, "message": str(exc)}
    print(json.dumps(result, indent=2, ensure_ascii=True, default=str))


if __name__ == "__main__":
    main()
