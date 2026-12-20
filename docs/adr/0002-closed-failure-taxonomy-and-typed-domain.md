# ADR 0002: Closed Failure Taxonomy and Typed Domain

- **Status:** Accepted
- **Date:** 2026-12-20

## Context

Self-Healing RAG needs a reliable way for graph nodes to diagnose retrieval problems, select repairs, verify answers, and record runs. If failure labels or data shapes are ad hoc, LLM outputs become hard to validate, repairs become inconsistent, and evaluation cannot compare runs. The domain layer must also be safe to import everywhere: no LLM calls, no network access, and no new runtime dependencies beyond the existing foundation.

## Decision

We define a closed failure taxonomy as `StrEnum` labels:

- `AMBIGUOUS_QUERY`
- `LEXICAL_MISS`
- `MULTI_HOP`
- `NEAR_MISS`
- `CHUNK_FRAGMENT`
- `KNOWLEDGE_GAP`
- `HALLUCINATION`

Each label has a single definition and a mapped repair action in `domain/taxonomy.py`. The diagnoser may only select the six retrieval failures (`RETRIEVAL_FAILURES`); `HALLUCINATION` is reserved for verifier output.

We also define typed Pydantic v2 domain models (`Chunk`, `ChunkGrade`, `GradeBatch`, `Diagnosis`, `Claim`, `ClaimCheck`, `QueryPlan`, `HistoryEntry`, `RunRecord`) with strict validation (`extra="forbid"`, `frozen=True`) and a shared `RAGState` TypedDict plus `initial_state()` for LangGraph node boundaries.

## Consequences

- A closed label set makes diagnosis testable, measurable, and easy to map to deterministic repair actions.
- Typed models validate structured LLM outputs at boundaries and reduce accidental shape drift across modules.
- Separating diagnoser labels from verifier-only `HALLUCINATION` prevents ambiguous control-flow decisions.
- The domain package remains dependency-light and side-effect free, so it can be used by retrieval, graph, evaluation, and API layers without runtime coupling.
- Adding a new failure type later is an explicit, versioned change that requires updating enums, taxonomy, docs, tests, and repair logic.
