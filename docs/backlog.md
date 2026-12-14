# Legacy Ledger Backlog

| ID | Item | Used in |
|---|---|---|
| LED-100 | Extract DB queries out of `app/routers/entries.py` into `app/services/ledger.py` | S06 (`P06.3`) |
| LED-101 | Add indexed `fiscal_quarter` column (`YYYY-Q1`..`YYYY-Q4`) with reversible migration | S06 (`P06.1`) |
| LED-102 | Add `GET /entries/export.csv` endpoint & category budget table (parallel session pair) | S10 |

## LED-100 Safe service extraction
All SQLAlchemy queries currently live inside `app/routers/entries.py`. Pin current endpoint behaviour with characterisation tests first, then refactor without altering response shapes or status codes.

## LED-101 Fiscal quarter column
Add `fiscal_quarter` (`String(7)`, indexed) with a safe default `"2027-Q1"` for existing rows and a tested `upgrade -> downgrade -> upgrade` Alembic migration.
