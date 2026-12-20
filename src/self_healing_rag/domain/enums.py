"""Domain enumerations for the self-healing RAG system."""

from enum import StrEnum


class FailureType(StrEnum):
    """Closed taxonomy of retrieval/answer failure labels."""

    AMBIGUOUS_QUERY = "AMBIGUOUS_QUERY"
    LEXICAL_MISS = "LEXICAL_MISS"
    MULTI_HOP = "MULTI_HOP"
    NEAR_MISS = "NEAR_MISS"
    CHUNK_FRAGMENT = "CHUNK_FRAGMENT"
    KNOWLEDGE_GAP = "KNOWLEDGE_GAP"
    HALLUCINATION = "HALLUCINATION"


class GradeLabel(StrEnum):
    """Relevance grade assigned to a retrieved chunk."""

    RELEVANT = "relevant"
    PARTIAL = "partial"
    IRRELEVANT = "irrelevant"


class RetrievalStrategy(StrEnum):
    """Retrieval strategy used to fetch candidate chunks."""

    VECTOR = "vector"
    BM25 = "bm25"
    HYBRID = "hybrid"
    DECOMPOSED = "decomposed"


class QueryType(StrEnum):
    """Classification of the user query."""

    SIMPLE = "simple"
    MULTI_HOP = "multi_hop"
    AMBIGUOUS = "ambiguous"
    OUT_OF_SCOPE = "out_of_scope"


class RunStatus(StrEnum):
    """Terminal or intermediate status of a RAG run."""

    ANSWERED = "answered"
    REFUSED = "refused"
    CLARIFY = "clarify"


class RepairAction(StrEnum):
    """Targeted repair action selected for a diagnosed failure."""

    SWITCH_TO_HYBRID = "SWITCH_TO_HYBRID"
    REWRITE_QUERY = "REWRITE_QUERY"
    DECOMPOSE = "DECOMPOSE"
    APPLY_FILTERS = "APPLY_FILTERS"
    EXPAND_NEIGHBOURS = "EXPAND_NEIGHBOURS"
    TRY_NEXT_STRATEGY_OR_REFUSE = "TRY_NEXT_STRATEGY_OR_REFUSE"
    REGENERATE_STRICT = "REGENERATE_STRICT"
