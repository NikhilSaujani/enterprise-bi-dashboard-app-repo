from __future__ import annotations

from datetime import datetime
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from .data_model import KPI


def _format_kpi_value(kpi: KPI) -> str:
    name = kpi.name.lower()
    if "pct" in name or "rate" in name or "growth" in name:
        return f"{kpi.value:.2f}%"
    if "orders" in name:
        return f"{int(kpi.value):,}"
    return f"Rs {kpi.value:,.2f}"


def _summary_table_html(df: pd.DataFrame, title: str) -> str:
    formatters = {
        "total_revenue": lambda v: f"Rs {v:,.0f}",
        "total_orders": lambda v: f"{int(v):,}",
    }
    html = df.head(5).to_html(index=False, classes="summary-table", border=0, justify="center", formatters=formatters)
    return f"<div class=table-card><h3>{title}</h3>{html}</div>"


def create_dashboard(kpis: list[KPI], summary_tables: dict[str, pd.DataFrame], destination: Path) -> None:
    """Create a polished interactive dashboard and write it to HTML."""
    destination.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M %Z")
    kpi_labels = [kpi.name.replace("_", " ").title() for kpi in kpis]
    kpi_values = [kpi.value for kpi in kpis]

    fig = make_subplots(
        rows=2,
        cols=2,
        specs=[[{"type": "xy", "colspan": 2}, None], [{"type": "xy"}, {"type": "xy"}]],
        subplot_titles=["Performance Snapshot", "Revenue by Region", "Revenue by Product"],
        vertical_spacing=0.16,
        horizontal_spacing=0.08,
    )

    fig.add_trace(
        go.Bar(
            x=kpi_labels,
            y=kpi_values,
            marker_color=["#2d7fc1", "#21a179", "#f49f1c", "#8e44ad", "#e04e39", "#17a2b8"],
            text=[_format_kpi_value(kpi) for kpi in kpis],
            textposition="auto",
            hovertemplate="%{x}: %{text}<extra></extra>",
        ),
        row=1,
        col=1,
    )

    region = summary_tables["region"]
    fig.add_trace(
        go.Bar(
            x=region["region"],
            y=region["total_revenue"],
            marker_color="#1f77b4",
            text=[f"Rs {v:,.0f}" for v in region["total_revenue"]],
            textposition="auto",
            hovertemplate="%{x}: Rs %{y:,.0f}<extra></extra>",
        ),
        row=2,
        col=1,
    )

    product = summary_tables["product"]
    fig.add_trace(
        go.Bar(
            x=product["product"],
            y=product["total_revenue"],
            marker_color="#ff7f0e",
            text=[f"Rs {v:,.0f}" for v in product["total_revenue"]],
            textposition="auto",
            hovertemplate="%{x}: Rs %{y:,.0f}<extra></extra>",
        ),
        row=2,
        col=2,
    )

    fig.update_layout(
        title_text="Enterprise Reporting & BI Dashboard",
        title_x=0.02,
        title_font=dict(size=26, family="Arial", color="#1f2c56"),
        template="plotly_white",
        height=940,
        margin=dict(t=110, l=40, r=40, b=40),
        paper_bgcolor="#f4f6f8",
        plot_bgcolor="#f4f6f8",
        font=dict(family="Arial", size=12, color="#2f3d56"),
    )

    fig.update_xaxes(showgrid=False, tickangle=-45)
    fig.update_yaxes(gridcolor="#e8ecf3", zerolinecolor="#d3dce6")

    chart_html = fig.to_html(full_html=False, include_plotlyjs="cdn")

    kpi_cards = "".join(
        f"<div class=metric-card><span class=metric-name>{kpi.name.replace('_', ' ').title()}</span>"
        f"<span class=metric-value>{_format_kpi_value(kpi)}</span>"
        f"<span class=metric-description>{kpi.description}</span></div>"
        for kpi in kpis
    )

    top_region = _summary_table_html(summary_tables["region"], "Top Regions")
    top_product = _summary_table_html(summary_tables["product"], "Top Products")
    top_segment = _summary_table_html(summary_tables["segment"], "Top Customer Segments")

    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8" />
    <title>Enterprise Reporting & BI Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <style>
        body {{ margin: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f4f6f8; color: #1f2c56; }}
        .page-wrapper {{ max-width: 1320px; margin: 0 auto; padding: 24px 24px 48px; }}
        .header {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 16px; margin-bottom: 24px; }}
        .header h1 {{ margin: 0; font-size: 2.4rem; letter-spacing: -0.02em; }}
        .header .meta {{ color: #5f6b8a; font-size: 0.95rem; }}
        .section-title {{ margin: 42px 0 18px; font-size: 1.2rem; letter-spacing: 0.01em; color: #2f3d56; }}
        .metric-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; }}
        .metric-card {{ background: linear-gradient(135deg, #ffffff 0%, #fcfdff 100%); border: 1px solid #e5e8ee; border-radius: 16px; padding: 20px 22px; box-shadow: 0 12px 32px rgba(45, 57, 86, 0.08); position: relative; overflow: hidden; }}
        .metric-card::before {{ content: ""; position: absolute; top: 0; left: 0; width: 6px; height: 100%; background: linear-gradient(180deg, #4b7bec, #20bf6b); border-radius: 0 0 8px 0; }}
        .metric-name {{ display: block; font-size: 0.85rem; color: #5f6b8a; text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 10px; }}
        .metric-value {{ display: block; font-size: 1.75rem; font-weight: 700; color: #0f2344; margin-bottom: 8px; }}
        .metric-description {{ display: block; font-size: 0.95rem; color: #5f6b8a; line-height: 1.5; }}
        .chart-panel {{ background: linear-gradient(180deg, #ffffff 0%, #f7f9fc 100%); border: 1px solid #e5e8ee; border-radius: 18px; padding: 18px; box-shadow: 0 16px 40px rgba(45, 57, 86, 0.08); }}
        .dashboard-sections {{ display: grid; gap: 24px; }}
        .tables-row {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px; margin-top: 28px; }}
        .table-card {{ background: #ffffff; border: 1px solid #e5e8ee; border-radius: 16px; padding: 18px; box-shadow: 0 8px 24px rgba(45, 57, 86, 0.05); }}
        .table-card h3 {{ margin: 0 0 14px; font-size: 1rem; color: #22304b; }}
        table.summary-table {{ width: 100%; border-collapse: collapse; font-size: 0.95rem; }}
        table.summary-table th, table.summary-table td {{ text-align: left; padding: 10px 12px; border-bottom: 1px solid #edf1f7; }}
        table.summary-table th {{ color: #5f6b8a; font-weight: 700; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.08em; }}
        table.summary-table tbody tr:last-child td {{ border-bottom: none; }}
    </style>
</head>
<body>
    <div class="page-wrapper">
        <div class="header">
            <div>
                <h1>Enterprise Reporting & BI Dashboard</h1>
                <p class="meta">Professional analytics summary for executives, managers, and analysts.</p>
            </div>
            <div class="meta">Updated: {timestamp}</div>
        </div>

        <div class="section-title">Key Performance Indicators</div>
        <div class="metric-grid">{kpi_cards}</div>

        <div class="section-title">Visual Performance Summary</div>
        <div class="chart-panel">{chart_html}</div>

        <div class="section-title">Top Summary by Segment</div>
        <div class="tables-row">
            {top_region}
            {top_product}
            {top_segment}
        </div>
    </div>
</body>
</html>
"""

    destination.write_text(html, encoding="utf-8")
