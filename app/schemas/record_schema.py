from pydantic import BaseModel, Field
from datetime import date
from enum import Enum

class RecordType(str, Enum):
    income = "income"
    expense = "expense"

class RecordCreate(BaseModel):
    amount: float = Field(gt=0)
    type: RecordType = RecordType.income
    category: str
    date: date
    notes: str | None = None


class RecordResponse(BaseModel):
    id: int
    user_id: int
    amount: float
    type: RecordType
    category: str
    date: date
    notes: str | None

    class Config:
        from_attributes = True