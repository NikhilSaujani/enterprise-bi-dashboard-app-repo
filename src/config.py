from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
REPORT_DIR = ROOT_DIR / "reports"
DATA_FILE = DATA_DIR / "sample_sales.csv"
DASHBOARD_FILE = REPORT_DIR / "dashboard.html"
KPI_EXPORT_FILE = REPORT_DIR / "executive_kpis.csv"
SUMMARY_EXPORT_FILE = REPORT_DIR / "sales_summary.csv"

ROLE_PERMISSIONS = {
    "executive": ["overview", "performance", "forecast", "export"],
    "manager": ["overview", "performance", "export"],
    "analyst": ["overview", "detailed", "export"],
}

# Standard KPI names for reporting
KPI_DEFINITIONS = {
    "total_sales": "Total sales revenue for the reporting period",
    "total_orders": "Total number of orders processed",
    "average_order_value": "Average revenue per order",
    "gross_margin_pct": "Gross margin percentage",
    "sales_growth_30d": "Sales growth compared with the prior 30-day period",
    "repeat_customer_rate": "Repeat customer rate among all buyers",
}
