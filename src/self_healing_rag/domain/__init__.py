"""Public domain API for the self-healing RAG system."""

from self_healing_rag.domain.enums import (
    FailureType,
    GradeLabel,
    QueryType,
    RepairAction,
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
from self_healing_rag.domain.state import RAGState, initial_state
from self_healing_rag.domain.taxonomy import (
    FAILURE_DEFINITIONS,
    REPAIR_ACTIONS,
    RETRIEVAL_FAILURES,
    format_label_definitions,
)

__all__ = [
    "Chunk",
    "ChunkGrade",
    "Claim",
    "ClaimCheck",
    "Diagnosis",
    "FAILURE_DEFINITIONS",
    "FailureType",
    "GradeBatch",
    "GradeLabel",
    "HistoryEntry",
    "QueryPlan",
    "QueryType",
    "RAGState",
    "REPAIR_ACTIONS",
    "RETRIEVAL_FAILURES",
    "RepairAction",
    "RetrievalStrategy",
    "RunRecord",
    "RunStatus",
    "format_label_definitions",
    "initial_state",
]
