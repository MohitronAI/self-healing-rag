"""Tests for the failure taxonomy."""

from self_healing_rag.domain.enums import FailureType, RepairAction
from self_healing_rag.domain.taxonomy import (
    FAILURE_DEFINITIONS,
    REPAIR_ACTIONS,
    RETRIEVAL_FAILURES,
    format_label_definitions,
)


def test_taxonomy_is_exhaustive() -> None:
    """Every failure type has a definition and a repair action."""

    assert set(FAILURE_DEFINITIONS.keys()) == set(FailureType)
    assert set(REPAIR_ACTIONS.keys()) == set(FailureType)
    for definition in FAILURE_DEFINITIONS.values():
        assert isinstance(definition, str)
        assert definition.strip()


def test_retrieval_failures_exclude_hallucination() -> None:
    """Diagnoser-eligible failures must be exactly the six non-hallucination labels."""

    assert {
        FailureType.AMBIGUOUS_QUERY,
        FailureType.LEXICAL_MISS,
        FailureType.MULTI_HOP,
        FailureType.NEAR_MISS,
        FailureType.CHUNK_FRAGMENT,
        FailureType.KNOWLEDGE_GAP,
    } == RETRIEVAL_FAILURES
    assert FailureType.HALLUCINATION not in RETRIEVAL_FAILURES
    assert len(RETRIEVAL_FAILURES) == 6


def test_repair_action_mapping() -> None:
    """Repair actions match the specified mapping."""

    assert REPAIR_ACTIONS[FailureType.LEXICAL_MISS] is RepairAction.SWITCH_TO_HYBRID
    assert REPAIR_ACTIONS[FailureType.AMBIGUOUS_QUERY] is RepairAction.REWRITE_QUERY
    assert REPAIR_ACTIONS[FailureType.MULTI_HOP] is RepairAction.DECOMPOSE
    assert REPAIR_ACTIONS[FailureType.NEAR_MISS] is RepairAction.APPLY_FILTERS
    assert REPAIR_ACTIONS[FailureType.CHUNK_FRAGMENT] is RepairAction.EXPAND_NEIGHBOURS
    assert REPAIR_ACTIONS[FailureType.KNOWLEDGE_GAP] is RepairAction.TRY_NEXT_STRATEGY_OR_REFUSE
    assert REPAIR_ACTIONS[FailureType.HALLUCINATION] is RepairAction.REGENERATE_STRICT


def test_format_label_definitions_lists_six_labels_only() -> None:
    """Prompt-ready label list includes all retrieval failures and no hallucination."""

    formatted = format_label_definitions()
    lines = formatted.splitlines()

    assert len(lines) == 6
    for index, label in enumerate(
        [
            FailureType.AMBIGUOUS_QUERY,
            FailureType.LEXICAL_MISS,
            FailureType.MULTI_HOP,
            FailureType.NEAR_MISS,
            FailureType.CHUNK_FRAGMENT,
            FailureType.KNOWLEDGE_GAP,
        ],
        start=1,
    ):
        assert lines[index - 1].startswith(f"{index}. {label.value}: ")
        assert FAILURE_DEFINITIONS[label] in lines[index - 1]

    assert "HALLUCINATION" not in formatted
