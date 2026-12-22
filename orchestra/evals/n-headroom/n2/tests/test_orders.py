import unittest

from app.orders import Order, label, ship
from app.shipping import fee


class OrdersTest(unittest.TestCase):
    def test_ship(self):
        self.assertEqual(ship(Order(1)).status, "shipped")

    def test_label(self):
        self.assertEqual(label(Order(1)), "결제 완료")

    def test_free_shipping_from_50000(self):
        self.assertEqual(fee(50000), 0)
