---
layout: default
title: The system
permalink: /system/
---

# The system

sm3 is a SQLite-backed state machine for running AI-agent sprints. It keeps the
plan, the work, and the review in a database so every step is visible and
recoverable.

If you are new to the project, start with the [short version](/) or ask INDEX.
This page is the technical tour.

## What it does

A project begins with a seed. The engine moves it through phases, dispatches the
right worker profile for each phase, and records the result. The pipeline is data
in SQLite, not a hardcoded list, so phases, guards, priorities, and branches can
change without rewriting the engine.

## Pipeline

The default phases are:

```
PLAN → WRITE → REVIEW → COMMIT → GATE
```

Phase definitions live in `pipeline_states`; allowed moves and their guards live
in `pipeline_transitions`. Every phase run, event, and dispatch is logged, so a
sprint can be inspected or replayed after the fact.

## Worker profiles

Worker roles are composed from reusable components:

- **Scribe** — specification, design, planning, review
- **Builder** — implementation, tests, lead work
- **Warden** — review and gate checks
- **Keeper** — repository and project stewardship
- **Courier** — handoffs
- **Origin** — the operator role

Profiles carry permissions, prompts, and mode-specific components. They render
into OpenCode agent definitions with `sm generate`.

## CLI

The `sm` CLI covers the loop:

```sh
sm seed
sm init my-project.db
sm run
sm sprint start
sm log
sm profile
sm status
sm generate
```

Run `sm --help` for the current command list.

## Operator dashboard

The read-only dashboard is a FastAPI + Jinja2 app over the same SQLite database.

| Route | Shows |
| --- | --- |
| `/` | System status |
| `/sprints` | Sprints, phase runs, dispatch counts |
| `/phases` | Phase history |
| `/dispatch` | Agent dispatch log |
| `/profiles` | Profiles and permissions |

See the [dashboard guide](/ui/) for setup and multi-database mode.

## Data model

The core tables are `profiles`, `components`, `profile_components`, `sprints`,
`phase_runs`, `pipeline_states`, `pipeline_transitions`, `file_contracts`,
`phase_events`, and `dispatch_log`. The schema is the source of truth for the
state machine.

## Run it

```sh
uv sync
uv run sm --help
uv run pytest -v
```

The project also includes a Docker setup and a separate operator dashboard.

## Source and demo

- [Source on GitHub](https://github.com/jpeckenpaugh/sm3)
- [30-second demo](/demos/latest/demo.webm)
- [Dashboard gallery](/demos/latest/gallery/01-operator-dashboard-overview.png)
- [Livive project page](https://www.livive.net/p/sm3/)
- [Read the story](/)
