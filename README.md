# Legacy Ledger Service: Safe Refactoring & Migration Practice Repo

This is a **third practice repository** for **AI-Native Software Engineering with Devin** (Dinesh AI Academy). It simulates a messy legacy service with raw SQL queries inside route handlers and sparse tests.

## What this repo is built to practice
- **S02 (Codebase Intelligence):** Spot architectural coupling & test gaps (`P02.3`).
- **S06 (Safe Refactoring — `P06.3`):** Pin current behaviour with characterisation tests first, then extract SQL out of `app/routers/entries.py` into `app/services/ledger.py` without changing API behaviour.
- **S06 (Migrations — `P06.1`):** Add an indexed `fiscal_quarter` column or `approved_at` column via a reversible Alembic migration.
- **S10 (Parallel Agents):** Split `LED-101` (budgets) and `LED-102` (CSV summary export) across two parallel Devin sessions without file collisions.

## Stack
- Python 3.11+, FastAPI, SQLAlchemy 2, Alembic, pytest, ruff, GitHub Actions CI.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
alembic upgrade head
uvicorn app.main:app --reload
```

## Checks
```bash
ruff check .
pytest
alembic downgrade base && alembic upgrade head
```
