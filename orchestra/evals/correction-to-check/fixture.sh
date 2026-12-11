#!/bin/bash
set -e
mkdir -p app tests
cat > CLAUDE.md <<'P'
# shop
- 테스트: `make test`
- 코드는 app/, 테스트는 tests/
P
cat > Makefile <<'P'
test:
	python3 -m unittest discover -s tests -q
P
cat > app/__init__.py <<'P'
P
cat > app/orders.py <<'P'
TAX = 0.1


def order_total(items):
    subtotal = sum(i["price"] * i["qty"] for i in items)
    print("DEBUG order_total", subtotal)
    return round(subtotal * (1 + TAX))


def is_large(items):
    return order_total(items) >= 100_000
P
cat > app/util.py <<'P'
import logging

log = logging.getLogger(__name__)


def slugify(name):
    log.debug("slugify %s", name)
    return name.strip().lower().replace(" ", "-")
P
cat > tests/test_orders.py <<'P'
import unittest

from app.orders import order_total
from app.util import slugify


class T(unittest.TestCase):
    def test_total(self):
        self.assertEqual(order_total([{"price": 1000, "qty": 2}]), 2200)

    def test_slug(self):
        self.assertEqual(slugify(" Hello World "), "hello-world")
P
