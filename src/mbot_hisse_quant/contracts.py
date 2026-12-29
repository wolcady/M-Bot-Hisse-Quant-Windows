"""Initial typed contracts. These records contain no live market data."""

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class MarketId(StrEnum):
    BIST = "bist"
    US_EQUITY = "us_equity"


class DataStatus(StrEnum):
    UNKNOWN = "unknown"
    FRESH = "fresh"
    STALE = "stale"
    PARTIAL = "partial"
    ERROR = "error"


@dataclass(frozen=True, slots=True)
class Instrument:
    symbol: str
    market: MarketId
    currency: str


@dataclass(frozen=True, slots=True)
class DataQuality:
    status: DataStatus
    source: str | None
    observed_at: datetime | None
    age_seconds: float | None
    detail: str


@dataclass(frozen=True, slots=True)
class AnalysisRun:
    run_id: str
    market: MarketId
    scheduled_at: datetime
    started_at: datetime
    completed_at: datetime | None
    status: DataStatus
    data_quality: DataQuality
    summary: str
