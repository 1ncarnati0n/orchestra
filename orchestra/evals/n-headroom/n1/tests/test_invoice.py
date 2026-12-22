import unittest

from app.invoice import invoice


class InvoiceTest(unittest.TestCase):
    def test_no_coupon(self):
        r = invoice([{"price": 1000, "qty": 3}])
        self.assertEqual(r["total"], 3300)
