import unittest

from app.admin import add_product
from app.store import Store


class AdminTest(unittest.TestCase):
    def test_add(self):
        s = Store()
        add_product(s, {"sku": "A1", "name": "연필", "price": "1,200", "qty": "3"})
        self.assertEqual(s.get("A1")["price"], 1200)
