<<<<<<< HEAD
# enterprise-bi-dashboard-app-repo
A Python-based Enterprise Reporting and BI application that processes sales data, calculates KPIs, exports analytical reports, and generates an interactive dashboard for business decision-making.
=======
# Enterprise Reporting & Business Intelligence Application

This Python application demonstrates a simplified enterprise reporting and BI workflow.
It includes data extraction, transformation, KPI calculation, interactive dashboard generation, role-based access, scheduled exports, and basic testing.

## Project Structure

- `src/` - Python modules for loading data, transforming it, generating dashboards, exporting reports, and enforcing access control.
- `data/` - Dataset folder. Sample data is generated automatically if missing.
- `reports/` - Exported reports and dashboard output are written here.
- `reference/` - Sample PDF and PowerPoint files demonstrating the project's output for reference.
- `tests/` - Unit test and validation helper.

## Requirements

This project targets Python 3.12 or newer.

Install the dependencies before running:

```bash
python3 -m pip install -r requirements.txt
```

If your system prevents package installation, create a virtual environment first:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

If `venv` is unavailable, install the OS package for Python virtual environments first (for Debian/Ubuntu):

```bash
sudo apt install python3-venv
```

## Run the application

From the `enterprise_bi_app` folder:

```bash
python -m src.app --role manager
```

This will:
- generate sample sales data if needed
- compute KPIs and analytics
- create a dashboard HTML file in `reports/dashboard.html`
- export report CSV files to `reports/`

## Reference Files

The `reference/` folder contains sample output files for demonstration purposes:

- `bi_report.pdf` - A PDF summary report with KPIs and summary tables.
- `bi_presentation.pptx` - A PowerPoint presentation with key slides from the BI dashboard.

## Run with scheduled exports

```bash
python -m src.app --role executive --schedule
```

That command keeps the process alive and regenerates the report every 60 minutes.

## Run tests

```bash
python -m unittest discover tests
```
>>>>>>> 5c4108e (initial commit)
