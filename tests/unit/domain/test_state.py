"""Tests for graph state helpers."""

import pytest

from self_healing_rag.domain.state import initial_state


def test_initial_state_returns_expected_keys() -> None:
    """initial_state returns the required starting state."""

    state = initial_state("  What is self-healing RAG?  ", 3)

    assert state == {
        "question": "What is self-healing RAG?",
        "attempts": 0,
        "max_attempts": 3,
        "history": [],
        "citations": [],
        "unsupported_claims": [],
        "filters": {},
        "sub_questions": [],
        "expand_neighbours": False,
        "diagnoses": [],
    }


def test_initial_state_rejects_invalid_question() -> None:
    """Questions must be 3..500 chars after stripping."""

    with pytest.raises(ValueError, match="question"):
        initial_state("ab", 3)
    with pytest.raises(ValueError, match="question"):
        initial_state("   a   ", 3)
    with pytest.raises(ValueError, match="question"):
        initial_state("a" * 501, 3)


def test_initial_state_rejects_invalid_max_attempts() -> None:
    """max_attempts must be between 1 and 5."""

    with pytest.raises(ValueError, match="max_attempts"):
        initial_state("valid question", 0)
    with pytest.raises(ValueError, match="max_attempts"):
        initial_state("valid question", 6)
