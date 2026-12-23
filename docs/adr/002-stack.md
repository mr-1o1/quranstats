# ADR-002: Technology stack for v0.1
Date: 2026-12-21 (uv) · Extended 2026-12-23 (full stack) · Status: Accepted

## Context
One developer, learning while building, one home server (Dell, Ubuntu) and a MacBook for development.
v0.1 needs to load two data files into a database and answer "how often does this word occur,
and where?" through an API and a simple web page. The setup has to be reproducible on the server
and simple enough to understand completely.

## Options
**Python environment**
- pip + pyenv: standard, but several separate tools glued together; slow.
- conda: built for scientific binaries we don't need; heavy; awkward in Docker.
- uv: one fast tool for Python version, venv and packages, with a lockfile; − new (2024), fewer tutorials.

**Database**
- SQLite: zero setup; − weak for concurrent web traffic, no pgvector for M7.
- PostgreSQL: robust, great Unicode/Arabic support, indexes, pgvector later; − needs a running server (Docker solves this).

**API**
- Flask: simple, mature; − no built-in validation or docs.
- FastAPI: type hints → automatic validation (Pydantic) and interactive docs at `/docs`; − younger ecosystem.

**UI**
- React/Next.js: full control; − a second language and build chain, and the designer comes later anyway.
- Streamlit: a web page in pure Python; − limited styling. Fine until the designer joins.

**Deployment**
- Kubernetes: built for many machines; − pure overhead on one server.
- Docker Compose: describes all services in one file, same setup on Mac and Dell.
- Cloudflare Tunnel: exposes the home server at quranstats.com without opening router ports.

## Decision
- **Python 3.11 + uv** (`uv sync --locked` on the server).
- **PostgreSQL**, accessed through **SQLAlchemy** with **Alembic** for schema migrations.
- **FastAPI + Pydantic** for the API (`GET /v1/words/{q}`).
- **Streamlit** for the UI. It calls the API only, never the database.
- **pytest** for tests; **pandas** for data exploration and the ingest script.
- **Docker Compose** on the Dell, exposed via **Cloudflare Tunnel**. **No Kubernetes**: revisit only
  with multiple machines, in a new ADR.

## Consequences
- Everything is Python, so there's one language to learn deeply.
- The server must run `uv sync --locked` so it can't drift from `uv.lock`.
- The UI-to-API boundary means the API is public-ready from day one (a later public API is cheap).
- Streamlit will be replaced or wrapped when the designer joins. Keep the logic in the API, not the UI.
- Postgres makes M7 (pgvector) possible without changing databases.
- A home server is a single point of failure: backups (M5) and monitoring (M6) are required.
