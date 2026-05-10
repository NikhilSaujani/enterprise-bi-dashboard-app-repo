from __future__ import annotations

import pandas as pd
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from pptx import Presentation
from pptx.util import Inches

from .data_model import KPI


def export_kpis(kpis: list[KPI], destination: Path) -> None:
    """Export KPI values to a CSV file."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(
        [{"kpi": kpi.name, "value": kpi.value, "description": kpi.description} for kpi in kpis]
    )
    df.to_csv(destination, index=False)


def export_summary_table(df: pd.DataFrame, destination: Path) -> None:
    """Export a summary table to a CSV file."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(destination, index=False)


def export_pdf(kpis: list[KPI], summary_tables: dict[str, pd.DataFrame], destination: Path) -> None:
    """Export a summary report to PDF."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(destination), pagesize=letter)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontSize=18, spaceAfter=30)
    heading_style = styles['Heading2']
    normal_style = styles['Normal']

    story = []

    # Title
    story.append(Paragraph("Enterprise Reporting & BI Summary Report", title_style))
    story.append(Spacer(1, 12))

    # KPIs Section
    story.append(Paragraph("Key Performance Indicators", heading_style))
    story.append(Spacer(1, 12))

    kpi_data = [["KPI", "Value", "Description"]]
    for kpi in kpis:
        value = f"{kpi.value:.2f}" if isinstance(kpi.value, float) else str(kpi.value)
        kpi_data.append([kpi.name.replace("_", " ").title(), value, kpi.description])

    kpi_table = Table(kpi_data)
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(kpi_table)
    story.append(Spacer(1, 24))

    # Summary Tables
    for name, df in summary_tables.items():
        story.append(Paragraph(f"Top {name.title()}", heading_style))
        story.append(Spacer(1, 12))

        table_data = [list(df.columns)]
        for _, row in df.head(5).iterrows():
            table_data.append([str(val) for val in row])

        table = Table(table_data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(table)
        story.append(Spacer(1, 24))

    doc.build(story)


def export_ppt(kpis: list[KPI], summary_tables: dict[str, pd.DataFrame], destination: Path) -> None:
    """Export a summary presentation to PowerPoint."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    prs = Presentation()

    # Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Enterprise Reporting & BI Dashboard"
    subtitle.text = "Professional Analytics Summary"

    # KPIs Slide
    bullet_slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Key Performance Indicators'
    tf = body_shape.text_frame
    for kpi in kpis:
        value = f"{kpi.value:.2f}" if isinstance(kpi.value, float) else str(kpi.value)
        p = tf.add_paragraph()
        p.text = f"{kpi.name.replace('_', ' ').title()}: {value}"
        p.level = 0

    # Summary Tables Slides
    for name, df in summary_tables.items():
        slide = prs.slides.add_slide(bullet_slide_layout)
        shapes = slide.shapes
        title_shape = shapes.title
        body_shape = shapes.placeholders[1]

        title_shape.text = f'Top {name.title()}'
        tf = body_shape.text_frame
        for _, row in df.head(5).iterrows():
            p = tf.add_paragraph()
            p.text = f"{row.iloc[0]}: {row.iloc[1]:,.0f}"
            p.level = 0

    prs.save(str(destination))
