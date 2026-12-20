"""Shared LangGraph state definitions for the self-healing RAG flow."""

from __future__ import annotations

from typing import TypedDict

from self_healing_rag.domain.enums import FailureType, QueryType, RetrievalStrategy, RunStatus
from self_healing_rag.domain.models import Chunk, ChunkGrade, Diagnosis, HistoryEntry


class RAGState(TypedDict, total=False):
    """Mutable graph state passed between LangGraph nodes."""

    question: str
    rewritten_query: str
    query_type: QueryType
    strategy: RetrievalStrategy
    sub_questions: list[str]
    filters: dict[str, str]
    expand_neighbours: bool
    chunks: list[Chunk]
    grades: list[ChunkGrade]
    diagnosis: Diagnosis
    answer: str
    citations: list[str]
    unsupported_claims: list[str]
    attempts: int
    max_attempts: int
    history: list[HistoryEntry]
    diagnoses: list[FailureType]
    status: RunStatus


def initial_state(question: str, max_attempts: int) -> RAGState:
    """Return the starting graph state for a question."""

    normalized_question = question.strip()
    if len(normalized_question) < 3 or len(normalized_question) > 500:
        raise ValueError("question must be between 3 and 500 characters after stripping")
    if max_attempts < 1 or max_attempts > 5:
        raise ValueError("max_attempts must be between 1 and 5")

    return {
        "question": normalized_question,
        "attempts": 0,
        "max_attempts": max_attempts,
        "history": [],
        "citations": [],
        "unsupported_claims": [],
        "filters": {},
        "sub_questions": [],
        "expand_neighbours": False,
        "diagnoses": [],
    }
