
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field

class ExpenseCategory(str, Enum):
    GROCERIES = "Groceries"
    DINING = "Dining"
    TRANSPORT = "Transport"
    UTILITIES = "Utilities"
    HOUSING = "Housing"
    SHOPPING = "Shopping"
    EDUCATION = "Education"
    HEALTHCARE = "Healthcare"
    ENTERTAINMENT = "Entertainment"
    TRAVEL = "Travel"
    OTHER = "Other"
class Expense(BaseModel):

    date: date
    description: str
    amount: float = Field(gt=0)
    currency: str
    category: ExpenseCategory
    spent_by: Optional[str] = None
    needs_confirmation: bool = False
    confirmation_reason: Optional[str] = None

from enum import Enum



class ExpenseExtraction(BaseModel):
    expenses: list[Expense]