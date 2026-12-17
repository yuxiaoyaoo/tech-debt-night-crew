import unittest
from app import total, greet
class T(unittest.TestCase):
    def test_total(self): self.assertEqual(total([1,2,3]), 6)
    def test_greet(self): self.assertEqual(greet("crew"), "hello crew")
