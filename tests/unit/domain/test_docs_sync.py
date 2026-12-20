"""Tests that keep domain taxonomy and docs in sync."""

from pathlib import Path

from self_healing_rag.domain.enums import FailureType


def test_architecture_mentions_every_failure_type() -> None:
    """Architecture doc should mention every FailureType name."""

    architecture = Path("docs/architecture.md").read_text(encoding="utf-8")
    for failure_type in FailureType:
        assert failure_type.name in architecture
