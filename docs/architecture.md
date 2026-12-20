# Architecture (Placeholder)

This document will describe the Self-Healing RAG system architecture.

## Failure labels

The system diagnoses retrieval/answer failures into one of the following seven labels:

1. `AMBIGUOUS_QUERY`
2. `LEXICAL_MISS`
3. `MULTI_HOP`
4. `NEAR_MISS`
5. `CHUNK_FRAGMENT`
6. `KNOWLEDGE_GAP`
7. `HALLUCINATION`

## Failure taxonomy

| Label | Definition | Detection signal | Repair action |
| --- | --- | --- | --- |
| `AMBIGUOUS_QUERY` | The question is vague or underspecified. | Low and similar retrieval scores across candidates. | `REWRITE_QUERY` |
| `LEXICAL_MISS` | The question contains exact identifiers, codes, or names that semantic search misses. | Query tokens (identifiers/codes/names) are absent from retrieved chunks. | `SWITCH_TO_HYBRID` |
| `MULTI_HOP` | The answer needs facts from two or more places. | Only part of the question is covered by retrieved evidence. | `DECOMPOSE` |
| `NEAR_MISS` | Retrieved chunks are on topic but about the wrong entity, version, or audience. | Chunks are marked related but do not answer the specific entity/version/audience. | `APPLY_FILTERS` |
| `CHUNK_FRAGMENT` | The relevant sentence is cut off from its context. | A relevant chunk is incomplete and has useful neighbours. | `EXPAND_NEIGHBOURS` |
| `KNOWLEDGE_GAP` | The answer is not in the corpus. | Nothing passes the grader after repair attempts. | `TRY_NEXT_STRATEGY_OR_REFUSE` |
| `HALLUCINATION` | The answer contains claims the retrieved chunks do not support. | The verifier finds unsupported claims. | `REGENERATE_STRICT` |

Notes:
- The diagnoser may choose only the six retrieval failures (`AMBIGUOUS_QUERY`, `LEXICAL_MISS`, `MULTI_HOP`, `NEAR_MISS`, `CHUNK_FRAGMENT`, `KNOWLEDGE_GAP`).
- `HALLUCINATION` is reported only by the verifier.

## Shared state

The LangGraph flow passes a typed `RAGState` (`TypedDict`, `total=False`) between nodes. Core keys:

- `question`: original user question.
- `rewritten_query`: clarified/rewritten query used for retrieval.
- `query_type`: query classification (`simple`, `multi_hop`, `ambiguous`, `out_of_scope`).
- `strategy`: active retrieval strategy (`vector`, `bm25`, `hybrid`, `decomposed`).
- `sub_questions`: decomposed sub-questions for multi-hop retrieval.
- `filters`: metadata filters (e.g., version/audience/entity) applied during retrieval.
- `expand_neighbours`: whether to fetch neighbouring chunks around relevant hits.
- `chunks`: retrieved `Chunk` candidates.
- `grades`: per-chunk `ChunkGrade` results.
- `diagnosis`: diagnosed retrieval `Diagnosis` (never `HALLUCINATION`).
- `answer`: generated answer text.
- `citations`: chunk/source identifiers supporting the answer.
- `unsupported_claims`: claim texts found unsupported by verification.
- `attempts`: number of retrieval/repair attempts completed.
- `max_attempts`: maximum allowed attempts.
- `history`: list of `HistoryEntry` attempt summaries.
- `diagnoses`: failure labels diagnosed during the run.
- `status`: run status (`answered`, `refused`, `clarify`).

### Counting semantics

- `attempts` counts repairs and regenerations. The first retrieval is not an attempt.
- `strategies_tried` lists every retrieval strategy used, including the first retrieval.
- Therefore `len(strategies_tried)` must be <= `attempts + 1`. A first-try success is valid with `attempts == 0` and one strategy.

Details on the LangGraph flow, repair strategies, and evaluation will be added in later steps.
