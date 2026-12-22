import unittest
from datetime import date

from app.checkout import pay


class CheckoutTest(unittest.TestCase):
    def test_vip(self):
        self.assertEqual(pay("VIP", 60000, date(2026, 12, 1)), 50000)
