from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

from .config import DATA_DIR, DATA_FILE


def generate_sample_data(path: Path = DATA_FILE, rows: int = 500) -> pd.DataFrame:
    """Generate a synthetic sales dataset and write it to CSV."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    regions = ["North", "South", "East", "West"]
    products = ["Widget A", "Widget B", "Service C", "Subscription D"]
    channels = ["Online", "Retail", "Partner"]
    customer_segments = ["Enterprise", "SMB", "Consumer"]
    customers = [f"CUST-{i:04d}" for i in range(1, 101)]
    statuses = ["Completed", "Returned", "Pending"]

    start_date = datetime.now() - timedelta(days=180)

    rows_data = []
    for order_id in range(1, rows + 1):
        order_date = start_date + timedelta(days=random.randint(0, 179))
        quantity = random.randint(1, 10)
        unit_price = round(random.uniform(50, 750), 2)
        cost = round(unit_price * random.uniform(0.45, 0.75), 2)
        rows_data.append(
            {
                "order_id": order_id,
                "order_date": order_date.strftime("%Y-%m-%d"),
                "region": random.choice(regions),
                "product": random.choice(products),
                "quantity": quantity,
                "unit_price": unit_price,
                "cost": cost,
                "revenue": round(quantity * unit_price, 2),
                "gross_margin": round(quantity * (unit_price - cost), 2),
                "sales_channel": random.choice(channels),
                "customer_segment": random.choice(customer_segments),
                "customer_id": random.choice(customers),
                "order_status": random.choices(statuses, weights=[0.8, 0.1, 0.1])[0],
            }
        )

    with path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=rows_data[0].keys())
        writer.writeheader()
        writer.writerows(rows_data)

    return load_sales_data(path)


def load_sales_data(path: Path = DATA_FILE) -> pd.DataFrame:
    """Load sales data from a CSV file into a pandas DataFrame."""
    if not path.exists():
        return generate_sample_data(path)

    df = pd.read_csv(path, parse_dates=["order_date"])
    df = df.sort_values("order_date")
    return df
