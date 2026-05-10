from dataclasses import dataclass

@dataclass
class KPI:
    """A simple KPI record for analytics and reporting."""
    name: str
    value: float
    description: str

@dataclass
class BIReport:
    """A consolidated report payload for export and dashboard rendering."""
    kpis: list["KPI"]
    summary_table: object
    details_table: object
