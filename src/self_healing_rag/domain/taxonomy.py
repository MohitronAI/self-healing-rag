"""Failure taxonomy definitions and repair mappings."""

from __future__ import annotations

from self_healing_rag.domain.enums import FailureType, RepairAction

FAILURE_DEFINITIONS: dict[FailureType, str] = {
    FailureType.AMBIGUOUS_QUERY: "The question is vague or underspecified.",
    FailureType.LEXICAL_MISS: (
        "The question contains exact identifiers, codes, or names that semantic search misses."
    ),
    FailureType.MULTI_HOP: "The answer needs facts from two or more places.",
    FailureType.NEAR_MISS: (
        "Retrieved chunks are on topic but about the wrong entity, version, or audience."
    ),
    FailureType.CHUNK_FRAGMENT: "The relevant sentence is cut off from its context.",
    FailureType.KNOWLEDGE_GAP: "The answer is not in the corpus.",
    FailureType.HALLUCINATION: ("The answer contains claims the retrieved chunks do not support."),
}

REPAIR_ACTIONS: dict[FailureType, RepairAction] = {
    FailureType.LEXICAL_MISS: RepairAction.SWITCH_TO_HYBRID,
    FailureType.AMBIGUOUS_QUERY: RepairAction.REWRITE_QUERY,
    FailureType.MULTI_HOP: RepairAction.DECOMPOSE,
    FailureType.NEAR_MISS: RepairAction.APPLY_FILTERS,
    FailureType.CHUNK_FRAGMENT: RepairAction.EXPAND_NEIGHBOURS,
    FailureType.KNOWLEDGE_GAP: RepairAction.TRY_NEXT_STRATEGY_OR_REFUSE,
    FailureType.HALLUCINATION: RepairAction.REGENERATE_STRICT,
}

RETRIEVAL_FAILURES: frozenset[FailureType] = frozenset(
    {
        FailureType.AMBIGUOUS_QUERY,
        FailureType.LEXICAL_MISS,
        FailureType.MULTI_HOP,
        FailureType.NEAR_MISS,
        FailureType.CHUNK_FRAGMENT,
        FailureType.KNOWLEDGE_GAP,
    }
)

_RETRIEVAL_FAILURE_ORDER: tuple[FailureType, ...] = (
    FailureType.AMBIGUOUS_QUERY,
    FailureType.LEXICAL_MISS,
    FailureType.MULTI_HOP,
    FailureType.NEAR_MISS,
    FailureType.CHUNK_FRAGMENT,
    FailureType.KNOWLEDGE_GAP,
)


def format_label_definitions() -> str:
    """Return a numbered prompt-ready list of retrieval failure labels."""

    lines: list[str] = []
    for index, label in enumerate(_RETRIEVAL_FAILURE_ORDER, start=1):
        lines.append(f"{index}. {label.value}: {FAILURE_DEFINITIONS[label]}")
    return "\n".join(lines)
