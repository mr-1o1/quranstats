# ADR-002: Decided to go with `uv` to setup the project
Date: 2026-12-21 · Status: Accepted

## Context
I need to work with python version 3.11 and more importantly, it needs to be reproducable on server machines.

## Options
- A: `pip`+`pyenv`: too slow and messy. would need to handle everything on my own.
- B: `conda`      : which is an overkill for this project
- C: `uv`         : fast(er) than two above! straightforward! and I'm beginning to like RUST!

## Decision
used `uv` because:
- its fast in comparison
- it keeps the record of environment, like python version and dependencies
- it updates the relevant files automatically and accordingly
- setting up on some other machine, which could have different OS, is easier and no-worry to match the packages.

## Consequences
- `pyproject.toml` and `uv.lock` need to be in order, else setup drifts from lockfile