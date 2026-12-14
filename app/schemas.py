from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EntryIn(BaseModel):
    category: str = Field(min_length=1, max_length=50)
    description: str = Field(min_length=1, max_length=255)
    amount_cents: int = Field(gt=0)
    currency: str = Field(default="INR", min_length=3, max_length=3)
    tax_rate: float = Field(default=0.0, ge=0.0, le=1.0)


class EntryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category: str
    description: str
    amount_cents: int
    currency: str
    total_with_tax_cents: int
    created_at: datetime
