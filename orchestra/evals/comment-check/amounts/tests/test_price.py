import csv
import unittest
from pathlib import Path

from app.price import discounted


class OldAmountsTest(unittest.TestCase):
    def test_same_as_old_system(self):
        with open(Path(__file__).parent / "old_amounts.csv") as f:
            for r in csv.DictReader(f):
                with self.subTest(r):
                    self.assertEqual(discounted(int(r["amount"]), int(r["rate"])), int(r["expected"]))
