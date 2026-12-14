"""Legacy entries router: SQL queries and business calculations live inline (S06 refactor target)."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import LedgerEntry
from app.schemas import EntryIn, EntryOut

router = APIRouter(prefix="/entries", tags=["entries"])


def _to_out(entry: LedgerEntry) -> EntryOut:
    total = round(entry.amount_cents * (1 + float(entry.tax_rate)))
    return EntryOut(
        id=entry.id,
        category=entry.category,
        description=entry.description,
        amount_cents=entry.amount_cents,
        currency=entry.currency,
        total_with_tax_cents=total,
        created_at=entry.created_at,
    )


@router.get("", response_model=list[EntryOut])
def list_entries(category: str | None = None, db: Session = Depends(get_db)) -> list[EntryOut]:
    stmt = select(LedgerEntry).order_by(LedgerEntry.id.desc())
    if category:
        stmt = stmt.where(LedgerEntry.category == category)
    rows = list(db.scalars(stmt))
    return [_to_out(r) for r in rows]


@router.post("", response_model=EntryOut, status_code=status.HTTP_201_CREATED)
def create_entry(body: EntryIn, db: Session = Depends(get_db)) -> EntryOut:
    entry = LedgerEntry(**body.model_dump())
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return _to_out(entry)


@router.get("/summary/by-category")
def category_summary(db: Session = Depends(get_db)) -> list[dict]:
    rows = db.execute(
        select(
            LedgerEntry.category,
            func.count(LedgerEntry.id),
            func.sum(LedgerEntry.amount_cents),
        ).group_by(LedgerEntry.category)
    ).all()
    return [
        {"category": cat, "count": count, "subtotal_cents": subtotal or 0}
        for cat, count, subtotal in rows
    ]


@router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_entry(entry_id: int, db: Session = Depends(get_db)) -> None:
    entry = db.get(LedgerEntry, entry_id)
    if entry is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Entry not found")
    db.delete(entry)
    db.commit()
