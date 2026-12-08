[![Livive](docs/assets/livive-banner.png)](https://www.livive.net/)

# genesis-sm (`sm3`)

DB-driven state machine engine for agentic sprint orchestration, built through forked-context role framing (Saraswati, Matsya, Kurma).

## Quick Start

```bash
uv sync
uv run sm --help
```

## Configuration

Default run settings live in [config/default.json](config/default.json). Override `backlog_file` or `signal_file` via `MATSYA_BACKLOG` and `MATSYA_SIGNAL` environment variables.

## Testing

```bash
uv run pytest -v
```

## Docker

```bash
docker compose -f docker/compose.yaml run --rm sm --help
```

## Documentation

- [Experiment Notes & Reflections](docs/experiment-notes.md)
- [Genesis Structure](docs/genesis-structure.md)

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/sm3)](https://getaiatlas.com/projects/jpeckenpaugh/sm3)
