
import csv
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# CSV storage location
CSV_FILE = BASE_DIR / "data" / "expenses.csv"

# CSV columns
CSV_HEADERS = [
    "date",
    "description",
    "amount",
    "currency",
    "category",
    "spent_by",
    "needs_confirmation",
    "confirmation_reason"
]


def save_expenses(expense_extraction):

    CSV_FILE.parent.mkdir(parents=True, exist_ok=True)

    expenses = []

    for expense in expense_extraction.expenses:

        expense_data = expense.model_dump(mode="json")

        # Format date as 22 Dec 2026
        expense_data["date"] = expense.date.strftime("%d %b %Y")

        expenses.append(expense_data)

    if not expenses:
        print("No expenses to save.")
        return

    file_exists = CSV_FILE.exists() and CSV_FILE.stat().st_size > 0

    with CSV_FILE.open(
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)

        if not file_exists:
            writer.writeheader()

        writer.writerows(expenses)

    print(f"{len(expenses)} expenses saved to {CSV_FILE}")
