# Expense Management Agent

A small Python project for recording family expenses from text or audio, organizing them in a CSV file, and generating spending summaries, charts, and a report with practical recommendations.

## Features

- Transcribes a recorded expense note with the OpenAI audio transcription API.
- Extracts individual expenses from a transcript into validated, structured records.
- Tracks date, description, amount, ISO currency code, category, spender, and confirmation notes.
- Appends extracted records to `data/expenses.csv`.
- Summarizes spending by currency and category, and creates category and monthly charts.
- Finds repeated merchants or expense descriptions and generates an AI assisted report and HTML dashboard.

## Requirements

- Python 3.10 or later
- An OpenAI API key with access to the models used by the scripts

Install the Python packages used by the project:

```bash
python -m pip install openai python-dotenv pydantic pandas matplotlib tabulate
```

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Keep `.env` private; it contains your API credentials.

## Project layout

```text
audio/recordings/       Audio input location for speechToText.py
charts/                 Generated spending charts
data/expenses.csv       Expense records used by analysis scripts
reports/                Generated Markdown and HTML reports
src/expense_models.py   Expense data models and allowed categories
src/speechToText.py     Audio transcription entry point
src/expense_extractor.py Transcript extraction and CSV saving
src/expense_analyzer.py Totals, category summaries, and charts
src/recommendation_agent.py Repeated expense analysis and report generation
transcripts/            Transcript text input/output
```

## Usage

Run commands from the project root. The scripts use project-relative paths for their input and output files.

### 1. Transcribe an audio note (optional)

Place an audio file at `audio/recordings/22Dec2026.m4a` (or update the path in `src/speechToText.py`), then run:

```bash
python src/speechToText.py
```

The transcript is written to `transcripts/sample_expense.txt`.

### 2. Extract expenses from a transcript

Put expense text in `transcripts/sample_expense.txt`, then run:

```bash
python src/expense_extractor.py
```

The model validates the extracted records and appends them to `data/expenses.csv`. Ambiguous or incomplete records can be flagged with `needs_confirmation` and `confirmation_reason`; check those rows before relying on the analysis.

### 3. Analyze expenses and create charts

```bash
python src/expense_analyzer.py
```

This prints totals and category breakdowns and writes charts under `charts/`. Totals are grouped by currency; different currencies are not converted or combined.

### 4. Generate the report and dashboard

```bash
python src/recommendation_agent.py
```

This reads `data/expenses.csv`, detects repeated descriptions, requests recommendations from the OpenAI API, and writes `reports/family_expense_report.md` and `reports/family_expense_dashboard.html`.

## Expense categories

The extractor uses these categories: Groceries, Dining, Transport, Utilities, Housing, Shopping, Education, Healthcare, Entertainment, Travel, and Other. Currency values should use ISO 4217 codes such as `EUR`, `USD`, or `INR`.

## Data notes

- `data/expenses.csv` is the source of truth for analysis. Keep its header and columns intact when editing it manually.
- The extractor appends records, so running it again on the same transcript will add duplicate entries. Review the CSV before rerunning.
- Recommendations depend on the recorded data and can be limited when the dataset is small or has no clear time period.
- Audio recordings and transcripts may contain sensitive personal or financial information. Store and share them accordingly.

## Tests

A model test is located at `src/test/test_expense_model.py`. The repository does not currently include dependency or test-runner configuration; install the requirements above and use your preferred test runner (for example, `pytest`) if you want to run it.
