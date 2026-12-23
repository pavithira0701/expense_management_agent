import pandas as pd
import os
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path

def generate_financial_summary(df):

    financial_summary = {}

    for currency in df["currency"].unique():

        currency_df = df[df["currency"] == currency]

        total_expenses = currency_df["amount"].sum()

        category_breakdown = (
            currency_df.groupby("category")["amount"]
            .sum()
            .to_dict()
        )

        highest_category = max(
            category_breakdown,
            key=category_breakdown.get
        )

        highest_category_amount = category_breakdown[highest_category]

        highest_category_percentage = (
            highest_category_amount / total_expenses
        ) * 100

        financial_summary[currency] = {
            "total_expenses": round(float(total_expenses), 2),
            "highest_spending_category": highest_category,
            "category_breakdown": category_breakdown,
            "highest_spending_percentage": round(
                float(highest_category_percentage), 2
            )
        }

    return financial_summary

def detect_repeated_expenses(df):

    repeated_expenses = (
        df.groupby(["currency", "description"])
        .agg(
            occurrence_count=("amount", "count"),
            total_amount=("amount", "sum"),
            average_amount=("amount", "mean")
        )
        .reset_index()
    )

    repeated_expenses = repeated_expenses[
        repeated_expenses["occurrence_count"] > 1
    ]

    if repeated_expenses.empty:
        print("No repeated expenses found.")
    else:
        print(repeated_expenses)

    return repeated_expenses

def generate_llm_recommendations(financial_summary, repeated_expenses):

    load_dotenv()

    client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )

    repeated_expenses_data = (
        repeated_expenses.to_dict(orient="records")
    )

    prompt = f"""
    Analyse the following family expense information.

    Financial Summary:
    {financial_summary}

    Repeated Expenses:
    {repeated_expenses_data}

    Provide:

    1. A brief overview of the family's spending.
    2. Observations about the highest spending categories.
    3. Any useful observations about repeated expenses.
    4. Three practical suggestions to manage expenses better.

    Important rules:
    - Do not calculate or invent financial totals.
    - Do not assume that one day's spending represents a monthly trend.
    - Do not combine different currencies.
    - If the dataset is too small, explicitly mention the limitation.
    - Keep recommendations practical and easy to understand.
    """

    response = client.responses.create(
        model="gpt-5.5",
        instructions=(
            "You are a practical family expense analysis assistant. "
            "Give evidence-based observations and avoid unsupported "
            "financial conclusions."
        ),
        input=prompt
    )

    return response.output_text

def generate_monthly_report(
    financial_summary,
    repeated_expenses,
    recommendations
):
    report = "# Family Monthly Expense Report\n\n"

    report += "## 1. Financial Summary\n\n"

    for currency, details in financial_summary.items():
        report += f"### Currency: {currency}\n"
        report += f"- Total expenses: {details['total_expenses']}\n"
        report += (
            f"- Highest spending category: "
            f"{details['highest_spending_category']}\n"
        )

        report += "\nCategory Breakdown:\n"
        for category, amount in details["category_breakdown"].items():
            report += f"- {category}: {amount} {currency}\n"

    report += "\n## 2. Repeated Expenses\n\n"

    if repeated_expenses.empty:
        report += "No repeated expenses found.\n"
    else:
        report += repeated_expenses.to_markdown(index=False)

    report += "\n\n## 3. Financial Recommendations\n\n"
    report += recommendations

    report_dir = Path("reports")
    report_dir.mkdir(exist_ok=True)

    report_path = report_dir / "family_expense_report.md"
    report_path.write_text(report, encoding="utf-8")

    print(f"\nReport generated: {report_path}")

if __name__ == "__main__":

    df = pd.read_csv("data/expenses.csv")

    financial_summary = generate_financial_summary(df)

    print("\nFinancial Summary:")

    for currency, details in financial_summary.items():
        print(f"\nCurrency: {currency}")
        print(details)

repeated_expenses = detect_repeated_expenses(df)
recommendations = generate_llm_recommendations(
    financial_summary,
    repeated_expenses
)

print("\nFamily Financial Recommendations:")
print(recommendations)

generate_monthly_report(
    financial_summary,
    repeated_expenses,
    recommendations
)

from report_generator import generate_dashboard

generate_dashboard(
    financial_summary,
    repeated_expenses,
    recommendations
)