import unittest
from reports import money, sales_line, refund_line, grade, truncate, percent


class T(unittest.TestCase):
    def test_money(self):
        self.assertEqual(money(3), "$3.00")
        self.assertEqual(sales_line("a", 3), "a: $3.00")
        self.assertEqual(refund_line("a", 3), "a: -$3.00")

    def test_grade(self):
        self.assertEqual(grade(95), "A")
        self.assertEqual(grade(65), "D")
        self.assertEqual(grade(10), "F")

    def test_truncate(self):
        self.assertEqual(truncate("short"), "short")
        self.assertEqual(truncate("x" * 30), "x" * 20 + "...")

    def test_percent(self):
        self.assertEqual(percent(1, 4), 25.0)
        self.assertEqual(percent(1, 0), 0.0)
