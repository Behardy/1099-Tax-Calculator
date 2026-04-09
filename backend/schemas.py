from pydantic import BaseModel
from typing import List

class IncomeInput(BaseModel):
    source: str
    amount: float
    expenses: float

class TaxRequest(BaseModel):
    incomes: List[IncomeInput]
    checks_per_year: int = 52
