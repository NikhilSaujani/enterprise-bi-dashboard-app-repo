import unittest
from pathlib import Path

from src.data_loader import generate_sample_data, load_sales_data
from src.transformer import compute_kpis


class PipelineTests(unittest.TestCase):
    def test_sample_data_generation_and_load(self):
        root = Path(__file__).resolve().parent.parent
        data_file = root / "data" / "sample_sales.csv"

        if data_file.exists():
            data_file.unlink()

        df = generate_sample_data(data_file, rows=20)
        self.assertFalse(df.empty)
        self.assertIn("revenue", df.columns)

        loaded = load_sales_data(data_file)
        self.assertEqual(len(df), len(loaded))

    def test_compute_kpis(self):
        root = Path(__file__).resolve().parent.parent
        data_file = root / "data" / "sample_sales.csv"
        df = load_sales_data(data_file)
        kpis = compute_kpis(df)
        self.assertTrue(len(kpis) >= 5)
        self.assertGreaterEqual(kpis[0].value, 0)


if __name__ == "__main__":
    unittest.main()
