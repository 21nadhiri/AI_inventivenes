# AGENTS.md

Instructions for AI coding agents working in this repository.

## Project
TRIZ contradiction analysis with pydantic-ai and a local Ollama model.
Pipeline: step A extract (`src/ainv/extract.py`) -> step B classify
(`src/ainv/classify.py`) -> step C matrix lookup (`src/ainv/triz.py`).

## Commands
- Install: `uv sync`
- Run pipeline: `uv run ainv "problem statement"`
- Tests: `uv run pytest`

## Conventions
- Python 3.13, dependencies managed with `uv` (never pip).
- Settings come from `.env` via `src/ainv/settings.py`; never commit `.env`.
- Default local model: `qwen3:14b` (Ollama at http://localhost:11434/v1).
- `src/ainv/schemas/` holds Pydantic models only -- no agents or LLM calls.
- `triz.py` must stay deterministic (no LLM calls).
- Standalone experiments go in `scripts/`.
