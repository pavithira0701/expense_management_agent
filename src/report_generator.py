
import json
from pathlib import Path


def generate_dashboard(financial_summary, repeated_expenses, recommendations):

    data = {
        "summary": financial_summary,
        "repeated": repeated_expenses.to_dict(orient="records"),
        "recommendations": recommendations
    }

    dashboard_data = json.dumps(data, default=str)

    html = """
<!DOCTYPE html>
<html>
<head>
    <title>Family Expense Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f9;
            margin: 30px;
            color: #263238;
        }
        h1 { color: #263b53; }
        .cards {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
        }
        .card {
            background: white;
            padding: 22px;
            border-radius: 12px;
            flex: 1;
            min-width: 180px;
            box-shadow: 0 2px 8px #ddd;
        }
        .charts {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 25px;
        }
        .panel {
            background: white;
            padding: 20px;
            border-radius: 12px;
            margin-top: 20px;
        }
        canvas { max-height: 300px; }
        .recommendations {
            line-height: 1.7;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>

<h1>Family Expense Dashboard</h1>
<p>Financial overview and recommendations</p>

<div id="summary" class="cards"></div>

<div class="charts">
    <div class="panel">
        <h3>Category-wise Spending</h3>
        <canvas id="categoryChart"></canvas>
    </div>
    <div class="panel">
        <h3>Spending Comparison</h3>
        <canvas id="barChart"></canvas>
    </div>
</div>

<div class="panel">
    <h2>Repeated Expenses</h2>
    <div id="repeated"></div>
</div>

<div class="panel">
    <h2>AI Financial Recommendations</h2>
    <div id="recommendations" class="recommendations"></div>
</div>

<script>
const data = __DASHBOARD_DATA__;

const summaryElement = document.getElementById("summary");
const currencies = Object.entries(data.summary);

currencies.forEach(([currency, details]) => {
    summaryElement.innerHTML += `
        <div class="card">
            <h3>Total Expenses</h3>
            <h2>${currency} ${details.total_expenses.toFixed(2)}</h2>
        </div>
        <div class="card">
            <h3>Highest Category</h3>
            <h2>${details.highest_spending_category}</h2>
            <p>${details.highest_spending_percentage}%</p>
        </div>
    `;

    const labels = Object.keys(details.category_breakdown);
    const amounts = Object.values(details.category_breakdown);

    new Chart(document.getElementById("categoryChart"), {
        type: "doughnut",
        data: {
            labels: labels,
            datasets: [{ data: amounts }]
        }
    });

    new Chart(document.getElementById("barChart"), {
        type: "bar",
        data: {
            labels: labels,
            datasets: [{
                label: `Expenses (${currency})`,
                data: amounts
            }]
        },
        options: {
            responsive: true,
            scales: { y: { beginAtZero: true } }
        }
    });
});

const repeated = document.getElementById("repeated");

if (data.repeated.length === 0) {
    repeated.textContent = "No repeated expenses found.";
} else {
    repeated.innerHTML = "<pre>" +
        JSON.stringify(data.repeated, null, 2) + "</pre>";
}

document.getElementById("recommendations").textContent =
    data.recommendations;
</script>

</body>
</html>
"""

    html = html.replace("__DASHBOARD_DATA__", dashboard_data)

    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "family_expense_dashboard.html"
    output_path.write_text(html, encoding="utf-8")

    print(f"Dashboard generated: {output_path}")
