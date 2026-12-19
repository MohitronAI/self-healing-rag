"""Unit tests for logging configuration."""

from __future__ import annotations

import json
import logging

from self_healing_rag.config import Settings
from self_healing_rag.logging_config import setup_logging


def test_setup_logging_sets_level_and_emits_single_line() -> None:
    """setup_logging should configure root logger and emit single-line JSON."""

    settings = Settings(log_level="DEBUG", _env_file=None)
    logger = logging.getLogger("self_healing_rag.test")

    setup_logging(settings)
    assert logging.getLogger().level == logging.DEBUG

    root_logger = logging.getLogger()
    assert len(root_logger.handlers) == 1
    handler = root_logger.handlers[0]
    assert isinstance(handler.formatter, logging.Formatter)

    record = logger.makeRecord(
        name=logger.name,
        level=logging.INFO,
        fn=__file__,
        lno=1,
        msg="hello world",
        args=(),
        exc_info=None,
    )
    formatted = handler.format(record)

    assert "\n" not in formatted
    payload = json.loads(formatted)
    assert payload["level"] == "INFO"
    assert payload["logger"] == "self_healing_rag.test"
    assert payload["message"] == "hello world"
    assert "timestamp" in payload
