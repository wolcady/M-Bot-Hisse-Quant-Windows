"""Validated local service configuration."""

from dataclasses import dataclass
import os


@dataclass(frozen=True, slots=True)
class AppConfig:
    host: str
    port: int
    log_level: str


def load_config() -> AppConfig:
    host = os.environ.get("MBOT_HOST", "127.0.0.1").strip()
    raw_port = os.environ.get("MBOT_PORT", "8765").strip()
    log_level = os.environ.get("MBOT_LOG_LEVEL", "INFO").strip().upper()

    if host not in {"127.0.0.1", "localhost"}:
        raise ValueError("MBOT_HOST must stay on the local machine in Phase 1.")

    try:
        port = int(raw_port)
    except ValueError as exc:
        raise ValueError("MBOT_PORT must be an integer.") from exc

    if not 1024 <= port <= 65535:
        raise ValueError("MBOT_PORT must be between 1024 and 65535.")

    if log_level not in {"DEBUG", "INFO", "WARNING", "ERROR"}:
        raise ValueError("MBOT_LOG_LEVEL must be DEBUG, INFO, WARNING, or ERROR.")

    return AppConfig(host=host, port=port, log_level=log_level)
