
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# CSV file location
CSV_FILE = BASE_DIR / "data" / "expenses.csv"

# Chart directory
CHART_DIR = Path(__file__).resolve().parent.parent / "charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)


def load_expenses():

    if not CSV_FILE.exists():
        raise FileNotFoundError(f"Expense file not found: {CSV_FILE}")

    df = pd.read_csv(CSV_FILE)

    if df.empty:
        print("No expenses available.")
        return df

    # Convert amount into numeric format
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    # Remove rows with invalid amounts
    df = df.dropna(subset=["amount"])

    return df


def calculate_total_expenses(df):

    if df.empty:
        print("No expenses available.")
        return

    # Group expenses by currency
    totals = df.groupby("currency")["amount"].sum()

    print("\nTotal Family Expenditure:\n")

    for currency, amount in totals.items():
        print(f"{currency}: {amount:.2f}")


def calculate_category_expenses(df):

    if df.empty:
        print("No expenses available.")
        return

    category_totals = (
        df.groupby(["currency", "category"])["amount"]
        .sum()
        .reset_index()
    )

    print("\nCategory-wise Expenditure:\n")
    print(category_totals.to_string(index=False))

def calculate_person_expenses(df):
    person_expenses = (
        df.groupby(["currency", "spent_by"])["amount"]
        .sum()
        .reset_index()
    )

    print("\nPerson-wise Expenditure:")
    print(person_expenses)

    return person_expenses

def plot_category_expenses(df):

    category_expenses = (
        df.groupby(["currency", "category"])["amount"]
        .sum()
        .reset_index()
    )

    for currency in category_expenses["currency"].unique():

        currency_data = category_expenses[
            category_expenses["currency"] == currency
        ]

        labels = currency_data["category"]
        amounts = currency_data["amount"]

        fig, ax = plt.subplots(figsize=(8, 6))

        ax.pie(
            amounts,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90,
            pctdistance=0.8
        )

        centre_circle = plt.Circle(
            (0, 0), 0.60, fc="white"
        )

        ax.add_artist(centre_circle)

        ax.set_title(
            f"Category-wise Expenditure ({currency})"
        )

        ax.axis("equal")

        chart_file = CHART_DIR / f"category_expenses_{currency}.png"

        plt.savefig(chart_file, bbox_inches="tight")
        plt.close()

        print(f"Chart saved: {chart_file}")

def plot_monthly_expenses(df):

    df["date"] = pd.to_datetime(df["date"])

    df["month"] = df["date"].dt.to_period("M").astype(str)

    monthly_expenses = (
        df.groupby(["currency", "month"])["amount"]
        .sum()
        .reset_index()
    )

    for currency in monthly_expenses["currency"].unique():

        currency_data = monthly_expenses[
            monthly_expenses["currency"] == currency
        ]

        fig, ax = plt.subplots(figsize=(9, 5))

        ax.bar(
            currency_data["month"],
            currency_data["amount"]
        )

        ax.set_title(f"Monthly Expenditure ({currency})")
        ax.set_xlabel("Month")
        ax.set_ylabel(f"Amount ({currency})")

        plt.xticks(rotation=45)
        plt.tight_layout()

        chart_file = CHART_DIR / f"monthly_expenses_{currency}.png"

        plt.savefig(chart_file)
        plt.close()

        print(f"Chart saved: {chart_file}")

if __name__ == "__main__":

    expenses_df = load_expenses()

    print("\nLoaded Expenses:\n")
    print(expenses_df)

    print("\nTotal number of expenses:", len(expenses_df))


    calculate_total_expenses(expenses_df)
    calculate_category_expenses(expenses_df)
    plot_category_expenses(expenses_df)
    plot_monthly_expenses(expenses_df)
    
