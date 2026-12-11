<p align="center">
  <a href="https://www.livive.net/">
    <img src="docs/assets/livive-banner.png" alt="Livive — interactive portfolio of games, AI/ML, vision, language, and dev tools" width="100%">
  </a>
</p>

# sm3

A SQLite-backed **state machine engine for orchestrating AI-agent sprints** — DB-defined phases and guarded transitions, role/permission profiles, file contracts, full dispatch and event logging, a Python CLI, and an operator dashboard.

[![CI](https://github.com/jpeckenpaugh/sm3/actions/workflows/ci.yml/badge.svg)](https://github.com/jpeckenpaugh/sm3/actions/workflows/ci.yml)
[![Live demo](https://img.shields.io/badge/demo-sm3.seekdepth.net-blue.svg)](https://sm3.seekdepth.net/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](#license)

**▶ [Visit the project site](https://sm3.seekdepth.net/)** — dashboard gallery, a
30-second demo, and the experiment notes behind the engine.

<p align="center">
  <a href="https://sm3.seekdepth.net/">
    <img src="demos/latest/gallery/01-operator-dashboard-overview.png" alt="genesis-sm operator dashboard: sprint, phase, dispatch, event, and profile counts with a recent-events table" width="100%">
  </a>
</p>
<p align="center"><sub>Operator dashboard · <a href="https://sm3.seekdepth.net/">Project site</a> · <a href="https://www.livive.net/p/sm3/">Livive project page</a></sub></p>

## What it is

- **DB-driven pipeline.** The phase sequence lives in SQLite (`pipeline_states`,
  `pipeline_transitions`), not a hardcoded list — guards, priorities, and
  parallel branches are data.
- **Agent roles as data.** Profiles compose reusable components through
  inheritance, carry explicit permissions, and render into OpenCode agent
  definitions.
- **Auditable by default.** File contracts, `phase_events`, and `dispatch_log`
  record what each phase produced, who ran it, and what was handed off.
- **One CLI for the whole loop.** `sm seed`, `init`, `run`, `sprint`, `log`,
  `profile`, `status`, and `generate` cover bootstrap through sprint teardown.
- **Operator visibility.** A FastAPI + Jinja2 dashboard shows live status, phase
  runs, dispatches, and profiles, with multi-database mode for observing several
  sprints at once.

## Quick start

```sh
uv sync
uv run sm --help
uv run pytest -v
```

Bootstrap a project and inspect its state:

```sh
uv run sm init my-project.db
uv run sm status
```

Docker:

```sh
docker compose -f docker/compose.yaml run --rm sm --help
```

Operator dashboard:

```sh
cd ui
pip install -r requirements.txt
SM_DB_PATH=/path/to/project.db ./start.sh
```

## Documentation

| Doc | Contents |
| --- | --- |
| [Experiment notes](docs/experiment-notes.md) | forked-context archetypes, the operator's confession, and external reviews |
| [Genesis structure](docs/genesis-structure.md) | workspace layout, Docker/Gitea setup, project bootstrap, and restart safety |
| [Operator dashboard](ui/README.md) | dashboard routes, environment variables, and multi-database mode |

## Project layout

```
src/genesis_sm/  engine: CLI, state machine, pipeline, schema, seed data
ui/              FastAPI operator dashboard (status, phases, dispatch, profiles)
docker/          container image and compose file
tests/           pytest suite
config/          default phase and script configuration
docs/            experiment notes and workspace architecture
demos/           30-second demo video and dashboard gallery
agents/          generated OpenCode agent definitions
profiles/        role and permission profile seeds
components/      reusable profile components
scripts/         phase scripts and operator utilities
backlog/         sprint backlog artifacts
```

## License

MIT, as declared in [`pyproject.toml`](pyproject.toml). No standalone `LICENSE`
file is checked in yet.

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/sm3)](https://getaiatlas.com/projects/jpeckenpaugh/sm3)
