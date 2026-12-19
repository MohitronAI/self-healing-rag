"""Logging configuration for the application."""

from __future__ import annotations

import json
import logging
from datetime import UTC, datetime
from typing import Any

from self_healing_rag.config import Settings, get_settings


class JsonLineFormatter(logging.Formatter):
    """Format log records as single-line JSON-style objects."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=True, separators=(",", ":"))


def setup_logging(settings: Settings | None = None) -> None:
    """Configure root logging with a single-line JSON-style formatter."""

    resolved_settings = settings or get_settings()
    level_name = resolved_settings.log_level.upper()
    level = getattr(logging, level_name, logging.INFO)

    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    handler = logging.StreamHandler()
    handler.setLevel(level)
    handler.setFormatter(JsonLineFormatter())

    root_logger.handlers.clear()
    root_logger.addHandler(handler)

    # Ensure common library loggers do not emit below the configured level.
    logging.captureWarnings(True)
