import sys
import os
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.inventory_engine import reconcile_inventory

class InventoryCalculationTests(unittest.TestCase):
    def test_inventory_reduction(self):
        inventory = {
            "1": {"product_name": "A", "current_stock": 20, "unit_price": 10, "category": "X"}
        }
        sales = {"1": 5}
        result = reconcile_inventory(inventory, sales)
        self.assertEqual(result[0]["final_stock"], 15)

    def test_inventory_not_negative(self):
        inventory = {
            "1": {"product_name": "A", "current_stock": 5, "unit_price": 10, "category": "X"}
        }
        sales = {"1": 10}
        result = reconcile_inventory(inventory, sales)
        self.assertEqual(result[0]["final_stock"], 0)

    def test_zero_stock_status(self):
        inventory = {
            "1": {"product_name": "A", "current_stock": 5, "unit_price": 10, "category": "X"}
        }
        sales = {"1": 5}
        result = reconcile_inventory(inventory, sales)
        self.assertEqual(result[0]["stock_status"], "OUT_OF_STOCK")

if __name__ == "__main__":
    unittest.main()