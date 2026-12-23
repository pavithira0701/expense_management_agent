
from datetime import date
from pathlib import Path

from openai import OpenAI
from dotenv import load_dotenv

from expense_models import ExpenseExtraction

from expense_csv_writer import save_expenses

# Load API key
load_dotenv()

# Initialise OpenAI client
client = OpenAI()


def extract_expenses(transcript: str) -> ExpenseExtraction:

    today = date.today()

    system_prompt = f"""
    You are a family expense extraction assistant.

    Today's date is {today}.

    Extract every individual expense from the user's transcript.

    Rules:
    1. Each transaction must be a separate expense.
    2. Extract date, description, amount and currency.
    3. Infer the category using the predefined categories.
    4. Never invent missing amounts or currencies.
    5. Flag missing or ambiguous information using
       needs_confirmation.
    6. Explain uncertainty using confirmation_reason.
    7. Identify spent_by only when explicitly mentioned.
    8. Resolve relative dates using today's date.
    9. If the date is not mentioned, use today's date.
    10. Do not combine separate transactions.
    11. Return currency using ISO 4217 codes only.
    Examples: EUR, INR, USD.
    12. Extract the merchant name or actual expense item
    as the description. Avoid generic phrases such as
    "Spent at" or "Spent for".
    13. Preserve merchant names as spoken. Do not invent
    or silently correct merchant names.
    14. If the merchant or expense description cannot
    be understood from the transcript, set
    needs_confirmation=True.
    15. Use only the exact predefined category values.
    """

    response = client.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": transcript
            }
        ],
        response_format=ExpenseExtraction
    )

    message = response.choices[0].message

    if message.refusal:
        raise ValueError(f"LLM refused the request: {message.refusal}")

    if message.parsed is None:
        raise ValueError("LLM did not return structured expense data")

    return message.parsed


if __name__ == "__main__":

    transcript_path = Path("transcripts/sample_expense.txt")

    transcript = transcript_path.read_text(encoding="utf-8")

    expenses = extract_expenses(transcript)

    print("\nExtracted expenses:\n")

    for expense in expenses.expenses:
        print(expense.model_dump())

    # Save validated expenses to CSV
    save_expenses(expenses)
