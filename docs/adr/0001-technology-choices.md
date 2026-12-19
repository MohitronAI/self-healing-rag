# ADR 0001: Technology Choices

- **Status:** Accepted
- **Date:** 2026-12-19

## Context

Self-Healing RAG is a retrieval-augmented generation system that grades its own retrieval and answers, diagnoses failure modes, applies targeted repairs, and refuses honestly when knowledge is missing. We need a foundation that supports a graph-based control flow, hybrid retrieval, typed schemas, observability, and disciplined engineering practices, while keeping the initial repository minimal and production-oriented.

## Decision

We will use the following technologies:

- **Orchestration:** LangGraph for the self-healing control flow (retrieve, grade, diagnose, repair, answer/refuse).
- **LLM/application primitives:** LangChain core pieces only (model abstraction, structured output, text splitters); avoid unnecessary LangChain surface area.
- **Vector store:** Qdrant for vector retrieval.
- **Keyword search:** BM25 for lexical retrieval (hybrid with vectors).
- **Schemas/config:** Pydantic (and pydantic-settings) for typed data models and runtime configuration.
- **Serving:** FastAPI for the API service and Streamlit for an operator/demo UI.
- **Packaging/runtime:** Docker and docker-compose for local packaging and reproducible runs.
- **Tracing/observability:** Langfuse for tracing and run inspection.
- **Evaluation:** RAGAS or DeepEval for RAG evaluation (final choice deferred until evaluation requirements are finalized).
- **Tooling:** `uv` for environment/package management, `ruff` for linting/formatting, `mypy` for type checking, `pytest` (with coverage) for tests, and `pre-commit` for local quality gates.
- **CI/CD:** GitHub Actions for CI and GitHub Container Registry (GHCR) for container images.

**Deferred:** Neo4j graph retrieval is deferred to a later version; the initial design will keep retrieval interfaces pluggable so a graph strategy can be added without rewriting the core flow.

## Consequences

- LangGraph provides an explicit, inspectable state machine for diagnose/repair loops, at the cost of learning its graph model.
- Using only LangChain core reduces dependency bloat but means we will implement some glue code ourselves.
- Hybrid retrieval (Qdrant + BM25) improves robustness across lexical and semantic misses but requires keeping indexes in sync.
- Pydantic gives strong runtime validation and clear schemas; strict typing adds upfront discipline but catches bugs early.
- FastAPI + Streamlit cover API and demo needs with minimal overhead; they are kept out of the foundation install until the serving layer is implemented.
- Docker/compose standardize local runs; container build details will be added when services exist.
- Langfuse and RAGAS/DeepEval enable measurable quality and tracing; final evaluation tool selection is deferred to avoid premature lock-in.
- uv/ruff/mypy/pytest/pre-commit provide fast, consistent developer workflows; CI enforces the same gates on every push/PR.
- Deferring Neo4j keeps v1 scope focused while preserving a path to multi-hop graph retrieval later.
