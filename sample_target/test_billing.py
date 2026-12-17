import unittest
from billing import invoice_total, apply_coupon, parse_amount, late_fee, refund_total


class T(unittest.TestCase):
    def test_invoice(self):
        self.assertEqual(invoice_total([("a", 10, 2)]), 22.0)
        self.assertEqual(invoice_total([("a", 10, 2)], discounts=[5]), 16.5)

    def test_coupon(self):
        self.assertEqual(apply_coupon(100, None), 100)
        self.assertEqual(apply_coupon(100, "SAVE10"), 90.0)
        self.assertEqual(apply_coupon(100, "X"), 100)

    def test_parse(self):
        self.assertEqual(parse_amount("$12.5"), 12.5)
        self.assertEqual(parse_amount("junk"), 0.0)

    def test_late_fee(self):
        self.assertEqual(late_fee(0, 100), 0.0)
        self.assertEqual(late_fee(10, 100), 1.5)
        self.assertEqual(late_fee(90, 100), 76.5)

    def test_refund(self):
        self.assertEqual(refund_total([("a", 10, 1)]), 11.0)
