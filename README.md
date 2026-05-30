# Document System Backend

Production-oriented FastAPI backend scaffold for document ingestion and retrieval.

## Tech Stack

- Python 3.12
- FastAPI
- SQLAlchemy 2.0 (async)
- PostgreSQL
- Alembic
- Pydantic v2
- uv
- Docker / Docker Compose

## Project Structure

```text
app/
  api/
    routes/
  core/
  models/
  schemas/
  repositories/
  services/
    storage/
    parsing/
    chunking/
    indexing/
    search/
  workers/
  infrastructure/
alembic/
storage/
tests/
```

## Quick Start

1. Copy environment file:

```bash
cp .env.example .env
```

2. Run with Docker:

```bash
docker compose up --build
```

3. Open API docs:

- http://localhost:8000/docs

## Migrations

Create a migration:

```bash
uv run alembic revision --autogenerate -m "init"
```

Apply migrations:

```bash
uv run alembic upgrade head
```

## Testing

```bash
uv run pytest
```

## Notes

- Business logic is intentionally not implemented yet.
- Storage layer is interface-driven with local filesystem implementation.
- Architecture keeps async boundaries explicit and ready for future:
  - pgvector integration
  - S3 storage backend
  - background queue worker integration
