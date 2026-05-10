from __future__ import annotations

import pandas as pd

from .config import KPI_DEFINITIONS
from .data_model import KPI


def compute_kpis(df: pd.DataFrame) -> list[KPI]:
    """Compute standard business KPIs from sales data."""
    total_sales = float(df.loc[df.order_status == "Completed", "revenue"].sum())
    completed_orders = df.loc[df.order_status == "Completed"]
    total_orders = float(len(completed_orders))
    average_order_value = float(completed_orders["revenue"].mean() or 0)
    gross_margin = float(completed_orders["gross_margin"].sum())
    gross_margin_pct = float((gross_margin / total_sales * 100) if total_sales else 0)

    most_recent_date = df["order_date"].max()
    last_30 = df[df["order_date"] >= most_recent_date - pd.Timedelta(days=30)]
    prior_30 = df[(df["order_date"] < most_recent_date - pd.Timedelta(days=30)) & (df["order_date"] >= most_recent_date - pd.Timedelta(days=60))]
    last_30_sales = float(last_30.loc[last_30.order_status == "Completed", "revenue"].sum())
    prior_30_sales = float(prior_30.loc[prior_30.order_status == "Completed", "revenue"].sum())
    sales_growth_30d = float(((last_30_sales - prior_30_sales) / prior_30_sales * 100) if prior_30_sales else 0)

    repeat_customers = completed_orders["customer_id"].duplicated().sum()
    unique_customers = completed_orders["customer_id"].nunique() if total_orders else 0
    repeat_customer_rate = float((repeat_customers / unique_customers * 100) if unique_customers else 0)

    return [
        KPI("total_sales", total_sales, KPI_DEFINITIONS["total_sales"]),
        KPI("total_orders", total_orders, KPI_DEFINITIONS["total_orders"]),
        KPI("average_order_value", average_order_value, KPI_DEFINITIONS["average_order_value"]),
        KPI("gross_margin_pct", gross_margin_pct, KPI_DEFINITIONS["gross_margin_pct"]),
        KPI("sales_growth_30d", sales_growth_30d, KPI_DEFINITIONS["sales_growth_30d"]),
        KPI("repeat_customer_rate", repeat_customer_rate, KPI_DEFINITIONS["repeat_customer_rate"]),
    ]


def build_summary_tables(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Build aggregated tables for business analysis and dashboards."""
    completions = df[df.order_status == "Completed"]

    summary_by_region = (
        completions.groupby("region")
        .agg(total_revenue=("revenue", "sum"), total_orders=("order_id", "count"))
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )

    summary_by_product = (
        completions.groupby("product")
        .agg(total_revenue=("revenue", "sum"), total_orders=("order_id", "count"))
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )

    summary_by_segment = (
        completions.groupby("customer_segment")
        .agg(total_revenue=("revenue", "sum"), total_orders=("order_id", "count"))
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )

    return {
        "region": summary_by_region,
        "product": summary_by_product,
        "segment": summary_by_segment,
    }


def filter_data_for_role(df: pd.DataFrame, role: str) -> pd.DataFrame:
    """Apply a role-based data filter if needed."""
    if role.lower() == "analyst":
        return df[df["sales_channel"] != "Partner"]
    return df
