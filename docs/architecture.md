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

Details on the LangGraph flow, repair strategies, and evaluation will be added in later steps.
