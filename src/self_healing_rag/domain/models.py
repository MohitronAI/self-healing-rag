"""Typed Pydantic models for the self-healing RAG domain."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from self_healing_rag.domain.enums import (
    FailureType,
    GradeLabel,
    QueryType,
    RetrievalStrategy,
    RunStatus,
)


class Chunk(BaseModel):
    """A retrieved document chunk."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str
    text: str = Field(min_length=1)
    source: str
    section: str | None = None
    version: str | None = None
    audience: str | None = None
    idx: int = Field(ge=0)
    score: float = 0.0


class ChunkGrade(BaseModel):
    """Relevance grade for a single chunk."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    chunk_id: str
    label: GradeLabel
    reason: str = Field(max_length=300)


class GradeBatch(BaseModel):
    """A batch of chunk grades with unique chunk IDs."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    grades: list[ChunkGrade]

    @field_validator("grades")
    @classmethod
    def reject_duplicate_chunk_ids(cls, grades: list[ChunkGrade]) -> list[ChunkGrade]:
        """Reject duplicate chunk IDs in a grade batch."""

        chunk_ids = [grade.chunk_id for grade in grades]
        if len(chunk_ids) != len(set(chunk_ids)):
            raise ValueError("duplicate chunk_id values are not allowed")
        return grades


class Diagnosis(BaseModel):
    """Diagnosed retrieval failure for a run."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    label: FailureType
    reason: str
    confidence: float = Field(ge=0.0, le=1.0)

    @field_validator("label")
    @classmethod
    def reject_hallucination(cls, label: FailureType) -> FailureType:
        """Reject HALLUCINATION because the diagnoser may not choose it."""

        if label is FailureType.HALLUCINATION:
            raise ValueError("HALLUCINATION is not a valid diagnoser label")
        return label


class Claim(BaseModel):
    """A claim extracted from an answer and its support status."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    claim: str = Field(min_length=1)
    supported: bool
    evidence: str | None = None


class ClaimCheck(BaseModel):
    """Verification result for answer claims."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    claims: list[Claim]

    @property
    def unsupported(self) -> list[str]:
        """Return claim texts that are not supported by evidence."""

        return [claim.claim for claim in self.claims if not claim.supported]


class QueryPlan(BaseModel):
    """Plan for how to retrieve evidence for a query."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    query_type: QueryType
    strategy: RetrievalStrategy
    filters: dict[str, str] = Field(default_factory=dict)


class HistoryEntry(BaseModel):
    """Summary of a retrieval attempt."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    strategy: RetrievalStrategy
    relevant: int = Field(ge=0)
    top_score: float


class RunRecord(BaseModel):
    """Persistent record of a completed or terminal run."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    request_id: str
    question: str
    status: RunStatus
    answer: str
    citations: list[str]
    attempts: int = Field(ge=0)
    strategies_tried: list[RetrievalStrategy]
    diagnoses: list[FailureType]
    latency_s: float | None = Field(default=None, ge=0.0)

    @model_validator(mode="after")
    def validate_consistency(self) -> RunRecord:
        """Validate basic internal consistency."""

        if self.attempts < len(self.strategies_tried):
            raise ValueError("attempts cannot be less than strategies_tried length")
        return self
