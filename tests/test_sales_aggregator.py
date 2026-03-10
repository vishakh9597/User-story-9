import sys
import os
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.sales_aggregator import aggregate_sales

class SalesAggregationTests(unittest.TestCase):
    def test_multiple_sales_aggregation(self):
        inventory = {"1": {}}
        sales = [
            {"product_id": "1", "transaction_date": "2024-04-10", "quantity_sold": "5"},
            {"product_id": "1", "transaction_date": "2024-04-12", "quantity_sold": "3"},
        ]
        result, processed, quality = aggregate_sales(sales, inventory)
        self.assertEqual(result["1"], 8)

if __name__ == "__main__":
    unittest.main()