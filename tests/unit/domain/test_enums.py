"""Tests for domain enums."""

from self_healing_rag.domain.enums import (
    FailureType,
    GradeLabel,
    QueryType,
    RepairAction,
    RetrievalStrategy,
    RunStatus,
)


def test_failure_type_members_match_exactly() -> None:
    """FailureType must contain exactly the seven expected names."""

    assert [member.name for member in FailureType] == [
        "AMBIGUOUS_QUERY",
        "LEXICAL_MISS",
        "MULTI_HOP",
        "NEAR_MISS",
        "CHUNK_FRAGMENT",
        "KNOWLEDGE_GAP",
        "HALLUCINATION",
    ]
    assert [member.value for member in FailureType] == [
        "AMBIGUOUS_QUERY",
        "LEXICAL_MISS",
        "MULTI_HOP",
        "NEAR_MISS",
        "CHUNK_FRAGMENT",
        "KNOWLEDGE_GAP",
        "HALLUCINATION",
    ]


def test_other_enum_values() -> None:
    """Other enums should expose the expected string values."""

    assert GradeLabel.RELEVANT.value == "relevant"
    assert GradeLabel.PARTIAL.value == "partial"
    assert GradeLabel.IRRELEVANT.value == "irrelevant"

    assert RetrievalStrategy.VECTOR.value == "vector"
    assert RetrievalStrategy.BM25.value == "bm25"
    assert RetrievalStrategy.HYBRID.value == "hybrid"
    assert RetrievalStrategy.DECOMPOSED.value == "decomposed"

    assert QueryType.SIMPLE.value == "simple"
    assert QueryType.MULTI_HOP.value == "multi_hop"
    assert QueryType.AMBIGUOUS.value == "ambiguous"
    assert QueryType.OUT_OF_SCOPE.value == "out_of_scope"

    assert RunStatus.ANSWERED.value == "answered"
    assert RunStatus.REFUSED.value == "refused"
    assert RunStatus.CLARIFY.value == "clarify"

    assert RepairAction.SWITCH_TO_HYBRID.value == "SWITCH_TO_HYBRID"
    assert RepairAction.REWRITE_QUERY.value == "REWRITE_QUERY"
    assert RepairAction.DECOMPOSE.value == "DECOMPOSE"
    assert RepairAction.APPLY_FILTERS.value == "APPLY_FILTERS"
    assert RepairAction.EXPAND_NEIGHBOURS.value == "EXPAND_NEIGHBOURS"
    assert RepairAction.TRY_NEXT_STRATEGY_OR_REFUSE.value == "TRY_NEXT_STRATEGY_OR_REFUSE"
    assert RepairAction.REGENERATE_STRICT.value == "REGENERATE_STRICT"
