import sys
from datetime import date
from pathlib import Path

import pytest
from pydantic import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from expense_models import Expense, ExpenseExtraction


def test_expense_date_is_parsed():
    expense = Expense(
        date="2026-12-22",
        description="Jumbo",
        amount=65,
        currency="EUR",
        category="Groceries",
    )

    assert expense.date == date(2026, 12, 22)


@pytest.mark.parametrize("amount", [0, -1])
def test_expense_rejects_non_positive_amount(amount):
    with pytest.raises(ValidationError):
        Expense(
            date="2026-12-22",
            description="Jumbo",
            amount=amount,
            currency="EUR",
            category="Groceries",
        )


def test_expense_extraction_contains_expenses():
    extraction = ExpenseExtraction(
        expenses=[
            Expense(
                date="2026-12-22",
                description="Jumbo",
                amount=65,
                currency="EUR",
                category="Groceries",
            ),
            Expense(
                date="2026-12-22",
                description="Coffee",
                amount=8,
                currency="EUR",
                category="Dining",
            ),
        ]
    )

    assert len(extraction.expenses) == 2
