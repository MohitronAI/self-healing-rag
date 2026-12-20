# self-healing-rag

[![CI](https://github.com/MohitronAI/self-healing-rag/actions/workflows/ci.yml/badge.svg)](https://github.com/MohitronAI/self-healing-rag/actions/workflows/ci.yml)

Self-Healing RAG is a retrieval-augmented generation system built with LangGraph. It grades its own retrieval and answers, diagnoses one of seven failure types (AMBIGUOUS_QUERY, LEXICAL_MISS, MULTI_HOP, NEAR_MISS, CHUNK_FRAGMENT, KNOWLEDGE_GAP, HALLUCINATION), applies a targeted repair, and refuses honestly when the knowledge is missing.

> **Status: under construction** — this repository currently contains the project foundation only (packaging, config, tests, CI). RAG components will be added in subsequent steps.

## Quickstart

Prerequisites: `git`, `uv`, and `make` (Python 3.11 is provided by `uv`).

```bash
# Install dependencies and pre-commit hooks
make install

# Run lint, typecheck, and tests
make check
```

## Repository layout

```text
.
├── .github/
│   ├── workflows/ci.yml
│   ├── dependabot.yml
│   └── pull_request_template.md
├── data/
│   ├── eval/                 # Evaluation datasets (placeholder)
│   └── raw/                  # Raw source data (placeholder)
├── docs/
│   ├── adr/
│   │   └── 0001-technology-choices.md
│   └── architecture.md
├── scripts/                  # Utility scripts (placeholder)
├── src/
│   └── self_healing_rag/
│       ├── api/
│       ├── evaluation/
│       ├── graph/
│       ├── ingestion/
│       ├── retrieval/
│       ├── __init__.py
│       ├── config.py
│       ├── logging_config.py
│       └── py.typed
├── tests/
│   ├── integration/
│   └── unit/
├── .editorconfig
├── .env.example
├── .gitattributes
├── .gitignore
├── .pre-commit-config.yaml
├── .python-version
├── LICENSE
├── Makefile
├── pyproject.toml
└── uv.lock
```

## Contributing

- **Branches:** create a short-lived branch from `main` (e.g., `feat/...`, `fix/...`, `chore/...`).
- **Commits:** use [Conventional Commits](https://www.conventionalcommits.org/) (e.g., `feat: ...`, `fix: ...`, `chore: ...`, `docs: ...`, `test: ...`, `ci: ...`).
- **Pull requests:** open a PR against `main`. Fill out the PR template, ensure `make check` passes locally, and keep changes focused and reviewable.

To run individual checks:

```bash
make lint
make typecheck
make test
make format
```
