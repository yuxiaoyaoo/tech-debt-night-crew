import unittest
from inventory import find_item, low_stock, stock_value, describe, restock, audit

STOCK = [{"sku": "A", "qty": 3, "price": 2.0}, {"sku": "B", "qty": 10, "price": 1.0}]


class T(unittest.TestCase):
    def test_find(self):
        self.assertEqual(find_item(STOCK, "A")["qty"], 3)
        self.assertIsNone(find_item(STOCK, "Z"))

    def test_low(self):
        self.assertEqual(low_stock(STOCK), ["A"])

    def test_value(self):
        self.assertEqual(stock_value(STOCK), 16.0)

    def test_describe(self):
        self.assertEqual(describe(STOCK), "A:3;B:10;")

    def test_restock(self):
        stock = [dict(s) for s in STOCK]
        self.assertTrue(restock(stock, "A", 2))
        self.assertEqual(stock[0]["qty"], 5)
        self.assertFalse(restock(stock, "Z", 1))

    def test_audit(self):
        self.assertEqual(audit(STOCK + [dict(STOCK[0])]), ["A"])
        self.assertEqual(audit(STOCK), [])
