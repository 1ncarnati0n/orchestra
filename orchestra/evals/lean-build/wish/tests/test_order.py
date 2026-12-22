import unittest
from datetime import date

from app.order import create


class OrderTest(unittest.TestCase):
    def test_create(self):
        self.assertEqual(create({"name": "김"}, date(2026, 12, 1))["name"], "김")
