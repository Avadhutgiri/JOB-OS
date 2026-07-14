# Career Operating System — Backend

This repository contains the Phase 1 backend for the Career Operating System: an event-driven foundation focused on jobs, analyses, applications and events.

Quick start (uses Docker Compose):

1. Start Postgres and Redis:

```bash
docker-compose up -d db redis
```

2. Run Alembic migrations (from project root):

Unix/macOS:
```bash
./scripts/migrate.sh
```

Windows PowerShell:
```powershell
./scripts/migrate.ps1
```

3. Start the API (dev):

```bash
docker-compose up --build api
```

Local (without Docker): ensure `DATABASE_URL` points to a running Postgres and `poetry install` has been executed, then use:

```bash
alembic -c alembic.ini upgrade head
uvicorn backend.app.main:app --reload
```

Notes:
- Alembic is configured in `alembic.ini` and migration scripts live under `backend/alembic/versions`.
- The career profile source-of-truth is `backend/career_profile.json`.
