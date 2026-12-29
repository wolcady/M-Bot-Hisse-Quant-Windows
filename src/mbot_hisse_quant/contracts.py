"""Typed domain contracts with no embedded market data."""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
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


class RecommendationState(StrEnum):
    ACTIVE = "active"
    UPDATED = "updated"
    EXPIRED = "expired"
    INVALIDATED = "invalidated"
    CLOSED = "closed"


class PositionEventType(StrEnum):
    BUY = "buy"
    ADD = "add"
    PARTIAL_SELL = "partial_sell"
    FULL_SELL = "full_sell"


class JobState(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


class NotificationState(StrEnum):
    UNREAD = "unread"
    READ = "read"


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


@dataclass(frozen=True, slots=True)
class Recommendation:
    recommendation_id: str
    instrument: Instrument
    state: RecommendationState
    created_at: datetime
    expires_at: datetime | None
    entry_low: Decimal | None
    entry_high: Decimal | None
    target_price: Decimal | None
    stop_price: Decimal | None
    quantity: int | None
    capital_amount: Decimal | None
    expected_return_pct: Decimal | None
    horizon_sessions: int | None
    rationale: tuple[str, ...]
    analysis_run_id: str


@dataclass(frozen=True, slots=True)
class PositionEvent:
    event_id: str
    instrument: Instrument
    event_type: PositionEventType
    occurred_at: datetime
    quantity: int
    unit_price: Decimal
    fees: Decimal
    note: str


@dataclass(frozen=True, slots=True)
class BacktestRun:
    backtest_id: str
    strategy_id: str
    market: MarketId
    state: JobState
    created_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    progress_pct: Decimal
    summary: str | None
    failure_reason: str | None


@dataclass(frozen=True, slots=True)
class Report:
    report_id: str
    report_type: str
    created_at: datetime
    title: str
    content_ref: str
    delivery_state: JobState
    delivered_at: datetime | None
    failure_reason: str | None


@dataclass(frozen=True, slots=True)
class Notification:
    notification_id: str
    created_at: datetime
    title: str
    message: str
    state: NotificationState
    category: str
    instrument: Instrument | None
