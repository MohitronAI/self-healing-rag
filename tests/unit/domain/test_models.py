"""Tests for domain Pydantic models."""

import pytest
from pydantic import ValidationError

from self_healing_rag.domain.enums import (
    FailureType,
    GradeLabel,
    QueryType,
    RetrievalStrategy,
    RunStatus,
)
from self_healing_rag.domain.models import (
    Chunk,
    ChunkGrade,
    Claim,
    ClaimCheck,
    Diagnosis,
    GradeBatch,
    HistoryEntry,
    QueryPlan,
    RunRecord,
)


def test_chunk_validation_and_round_trip() -> None:
    """Chunk accepts valid data and round-trips through JSON."""

    chunk = Chunk(
        id="c1",
        text="hello",
        source="doc.md",
        section="intro",
        version="v1",
        audience="dev",
        idx=0,
        score=0.42,
    )
    assert chunk.score == 0.42
    restored = Chunk.model_validate_json(chunk.model_dump_json())
    assert restored == chunk

    with pytest.raises(ValidationError):
        Chunk(id="c2", text="", source="doc.md", idx=0)
    with pytest.raises(ValidationError):
        Chunk(id="c3", text="x", source="doc.md", idx=-1)


def test_chunk_grade_and_batch_validation() -> None:
    """GradeBatch rejects duplicate chunk IDs."""

    grades = GradeBatch(
        grades=[
            ChunkGrade(chunk_id="c1", label=GradeLabel.RELEVANT, reason="matches"),
            ChunkGrade(chunk_id="c2", label=GradeLabel.IRRELEVANT, reason="off topic"),
        ]
    )
    assert len(grades.grades) == 2

    with pytest.raises(ValidationError, match="duplicate chunk_id"):
        GradeBatch(
            grades=[
                ChunkGrade(chunk_id="c1", label=GradeLabel.RELEVANT, reason="a"),
                ChunkGrade(chunk_id="c1", label=GradeLabel.PARTIAL, reason="b"),
            ]
        )

    with pytest.raises(ValidationError):
        ChunkGrade(chunk_id="c1", label=GradeLabel.RELEVANT, reason="x" * 301)


def test_diagnosis_validation_and_round_trip() -> None:
    """Diagnosis accepts retrieval failures and rejects hallucination."""

    diagnosis = Diagnosis(label=FailureType.LEXICAL_MISS, reason="missing code", confidence=0.8)
    restored = Diagnosis.model_validate_json(diagnosis.model_dump_json())
    assert restored == diagnosis

    with pytest.raises(ValidationError):
        Diagnosis(label=FailureType.MULTI_HOP, reason="x", confidence=1.5)
    with pytest.raises(ValidationError):
        Diagnosis(label=FailureType.MULTI_HOP, reason="x", confidence=-0.1)
    with pytest.raises(ValidationError, match="HALLUCINATION"):
        Diagnosis(label=FailureType.HALLUCINATION, reason="bad", confidence=0.9)


def test_claim_check_unsupported() -> None:
    """ClaimCheck.unsupported returns only unsupported claim texts."""

    check = ClaimCheck(
        claims=[
            Claim(claim="supported claim", supported=True, evidence="chunk:1"),
            Claim(claim="unsupported claim", supported=False, evidence=None),
            Claim(claim="another unsupported", supported=False),
        ]
    )
    assert check.unsupported == ["unsupported claim", "another unsupported"]

    with pytest.raises(ValidationError):
        Claim(claim="", supported=True)


def test_query_plan_history_and_run_record() -> None:
    """QueryPlan, HistoryEntry, and RunRecord validate and round-trip."""

    plan = QueryPlan(
        query_type=QueryType.SIMPLE,
        strategy=RetrievalStrategy.HYBRID,
        filters={"version": "v1"},
    )
    assert plan.filters == {"version": "v1"}

    history = HistoryEntry(strategy=RetrievalStrategy.VECTOR, relevant=2, top_score=0.9)
    assert history.relevant == 2

    with pytest.raises(ValidationError):
        HistoryEntry(strategy=RetrievalStrategy.VECTOR, relevant=-1, top_score=0.1)

    record = RunRecord(
        request_id="r1",
        question="What is X?",
        status=RunStatus.ANSWERED,
        answer="X is ...",
        citations=["c1"],
        attempts=1,
        strategies_tried=[RetrievalStrategy.VECTOR],
        diagnoses=[],
        latency_s=0.12,
    )
    restored = RunRecord.model_validate_json(record.model_dump_json())
    assert restored == record

    with pytest.raises(ValidationError):
        RunRecord(
            request_id="r2",
            question="Q",
            status=RunStatus.REFUSED,
            answer="",
            citations=[],
            attempts=-1,
            strategies_tried=[],
            diagnoses=[],
        )

    with pytest.raises(ValidationError):
        RunRecord(
            request_id="r3",
            question="Q",
            status=RunStatus.REFUSED,
            answer="",
            citations=[],
            attempts=0,
            strategies_tried=[RetrievalStrategy.VECTOR],
            diagnoses=[],
        )

    with pytest.raises(ValidationError):
        RunRecord(
            request_id="r4",
            question="Q",
            status=RunStatus.REFUSED,
            answer="",
            citations=[],
            attempts=1,
            strategies_tried=[],
            diagnoses=[],
            latency_s=-0.1,
        )


def test_models_forbid_extra_and_are_frozen() -> None:
    """Domain models should reject extra fields and be immutable."""

    chunk = Chunk(id="c1", text="hello", source="doc.md", idx=0)
    with pytest.raises(ValidationError):
        Chunk.model_validate(
            {"id": "c1", "text": "hello", "source": "doc.md", "idx": 0, "extra": "x"}
        )
    with pytest.raises((ValidationError, TypeError)):
        chunk.text = "changed"  # type: ignore[misc]
