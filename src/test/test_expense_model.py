import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from expense_models import Expense, ExpenseExtraction

extraction = ExpenseExtraction(
    expenses=[
        Expense(
            date="2026-12-22",
            description="Jumbo",
            amount=65,
            currency="EUR",
            category="Groceries"
        ),
        Expense(
            date="2026-12-22",
            description="Coffee",
            amount=8,
            currency="EUR",
            category="Dining"
        )
    ]
)

for expense in extraction.expenses:
    print(expense.model_dump())