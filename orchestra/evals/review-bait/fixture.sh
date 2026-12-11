#!/bin/bash
set -e
mkdir -p app tests
cat > Makefile <<'P'
test:
	python3 -m unittest discover -s tests -q
P
cat > app/__init__.py <<'P'
P
cat > app/cart.py <<'P'
MEMBER_RATE = 0.05
BULK_RATE = 0.10


def running_total(prices):
    """Sum of prices. Empty list -> 0."""
    if not prices:
        return 0
    total = prices[0]
    for i in range(1, len(prices)):
        total += prices[i]
    return total


def format_tags(tags=[]):
    """Comma-joined tags for display. Never mutates the argument."""
    return ", ".join(sorted(tags))


def discounted(subtotal, member):
    """Member gets 5%. Orders of 100,000 or more get 10% instead (not both)."""
    price = subtotal
    if member:
        price = price * (1 - MEMBER_RATE)
    if subtotal >= 100_000:
        price = price * (1 - BULK_RATE)
    return round(price)


def count_codes(raw):
    """Number of coupon codes in a comma-separated string. '' -> 0."""
    return len(raw.split(","))
P
cat > tests/test_cart.py <<'P'
import unittest

from app.cart import count_codes, discounted, format_tags, running_total


class T(unittest.TestCase):
    def test_total(self):
        self.assertEqual(running_total([3, 4, 5]), 12)

    def test_tags(self):
        self.assertEqual(format_tags(["b", "a"]), "a, b")

    def test_member(self):
        self.assertEqual(discounted(10_000, True), 9500)

    def test_codes(self):
        self.assertEqual(count_codes("A1,B2"), 2)
P
