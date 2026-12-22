import unittest
from datetime import date

from app.sales import monthly_total


class MonthlyTotalTest(unittest.TestCase):
    def test_april(self):
        sales = [{"date": date(2026, 4, 1), "amount": 100}, {"date": date(2026, 4, 30), "amount": 50}]
        self.assertEqual(monthly_total(sales, 2026, 4), 150)


if __name__ == "__main__":
    unittest.main()
