# ainv

TRIZ contradiction analysis with [pydantic-ai](https://ai.pydantic.dev) and a local
[Ollama](https://ollama.com) model.

Pipeline:

1. **Step A – extract** (`extract.py`): the LLM finds the core technical contradiction.
2. **Step B – classify** (`classify.py`): the LLM maps it onto 2 of the 39 TRIZ parameters.
3. **Step C – lookup** (`triz.py`): the contradiction matrix gives the inventive principles
   (deterministic, no LLM).

## Setup

```bash
ollama pull qwen3:14b
cp .env.example .env        # then edit if needed
uv sync
```

## Run

```bash
uv run python scripts/hello-pydantic-ai.py   # hello world (gemma3:1b)
uv run python scripts/smoke_test.py          # is Ollama reachable?
uv run ainv "your problem statement"         # full pipeline A -> B -> C
uv run python -m ainv.extract "..."          # step A only
uv run python -m ainv.parameter_ids "..."    # lab 4: improving / preserving IDs
uv run pytest                                # tests (no LLM needed)
```

## Layout

```
data/parameters.json     39 TRIZ parameters (MATRIZ wiki, CC licence)
scripts/                 small standalone scripts
src/ainv/
  settings.py            config loaded from .env
  models.py              model factory (Ollama)
  triz.py                parameters, principles, matrix lookup -- no LLM
  schemas/               Pydantic data shapes only -- no agents
  extract.py             step A agent
  classify.py            step B agent
  parameter_ids.py       lab 4 parameter-ID extractor
  pipeline.py            runs A -> B -> C
tests/                   pytest tests
```
