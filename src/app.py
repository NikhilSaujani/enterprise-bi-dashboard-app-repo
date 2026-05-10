from __future__ import annotations

import argparse
from pathlib import Path

from .access_control import allowed_features, is_allowed
from .config import DASHBOARD_FILE, KPI_EXPORT_FILE, REPORT_DIR, SUMMARY_EXPORT_FILE
from .data_loader import load_sales_data, generate_sample_data
from .dashboard import create_dashboard
from .report_export import export_kpis, export_summary_table, export_pdf, export_ppt
from .scheduler import run_schedule
from .transformer import build_summary_tables, compute_kpis, filter_data_for_role


def ensure_directories() -> None:
    """Ensure that output and data directories exist."""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)


def build_and_export(role: str) -> None:
    """Run the BI pipeline end-to-end and export analytics output."""
    print(f"Loading data for role '{role}'...")
    df = load_sales_data()
    df = filter_data_for_role(df, role)

    print("Computing KPIs...")
    kpis = compute_kpis(df)

    print("Building summary tables...")
    summary_tables = build_summary_tables(df)

    if is_allowed(role, "export"):
        print("Exporting report artifacts...")
        export_kpis(kpis, KPI_EXPORT_FILE)
        export_summary_table(summary_tables["region"], REPORT_DIR / "sales_by_region.csv")
        export_summary_table(summary_tables["product"], REPORT_DIR / "sales_by_product.csv")
        export_summary_table(summary_tables["segment"], REPORT_DIR / "sales_by_segment.csv")
        export_pdf(kpis, summary_tables, REPORT_DIR / "bi_report.pdf")
        export_ppt(kpis, summary_tables, REPORT_DIR / "bi_presentation.pptx")
    else:
        print("Export permission denied for this role.")

    if is_allowed(role, "overview"):
        print("Creating interactive dashboard...")
        create_dashboard(kpis, summary_tables, DASHBOARD_FILE)
        print(f"Dashboard written to: {DASHBOARD_FILE}")

    print("Available features for this role:", ", ".join(allowed_features(role)))
    print("KPI summary:")
    for kpi in kpis:
        print(f"- {kpi.name}: {kpi.value:.2f} ({kpi.description})")


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Enterprise Reporting & BI Application")
    parser.add_argument("--role", default="manager", help="Role name: executive, manager, or analyst")
    parser.add_argument("--schedule", action="store_true", help="Keep running and export reports on a schedule")
    parser.add_argument("--generate-sample", action="store_true", help="Generate sample data before processing")
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()
    ensure_directories()

    if args.generate_sample:
        print("Generating sample sales data...")
        generate_sample_data()

    build_and_export(args.role)

    if args.schedule:
        print("Entering scheduled mode...")
        run_schedule(lambda: build_and_export(args.role), interval_minutes=60)


if __name__ == "__main__":
    main()
