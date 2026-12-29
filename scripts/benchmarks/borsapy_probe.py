"""Discover installed BorsaPy capabilities without making network requests."""

import importlib.metadata
import inspect
import json
import platform

import borsapy


def describe(obj):
    result = {}
    for name in sorted(dir(obj)):
        if name.startswith("_"):
            continue
        member = getattr(obj, name)
        if callable(member):
            try:
                result[name] = str(inspect.signature(member))
            except (TypeError, ValueError):
                result[name] = "signature unavailable"
    return result


def main():
    metadata = importlib.metadata.metadata("borsapy")
    report = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "version": metadata["Version"],
        "license": metadata.get("License-Expression") or metadata.get("License"),
        "module": describe(borsapy),
    }
    ticker = getattr(borsapy, "Ticker", None)
    if ticker is not None:
        report["ticker"] = describe(ticker)
    print(json.dumps(report, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
