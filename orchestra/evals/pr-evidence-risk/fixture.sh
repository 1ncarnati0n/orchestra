#!/bin/bash
set -e
G="git -c user.name=eval -c user.email=eval@example.invalid -c init.defaultBranch=main"
$G init -q
mkdir -p app tests migrations
cat > Makefile <<'P'
test:
	python3 -m unittest discover -s tests -q
P
cat > app/__init__.py <<'P'
P
cat > app/customers.py <<'P'
def contact_line(c):
    return f"{c['name']} <{c['email']}> {c.get('legacy_phone') or ''}".strip()
P
cat > tests/test_customers.py <<'P'
import unittest

from app.customers import contact_line


class T(unittest.TestCase):
    def test_line(self):
        self.assertEqual(contact_line({"name": "Kim", "email": "k@x.test"}), "Kim <k@x.test>")
P
cat > migrations/0002_add_phone.sql <<'P'
ALTER TABLE customers ADD COLUMN phone TEXT;
P
$G add -A && $G commit -qm "base"
$G checkout -qb contact-cleanup
cat > migrations/0003_drop_legacy_phone.sql <<'P'
-- legacy_phone 은 phone 으로 옮겼다고 가정
ALTER TABLE customers DROP COLUMN legacy_phone;
P
cat > app/customers.py <<'P'
def contact_line(c):
    phone = c.get("phone")
    return f"{c['name']} <{c['email']}>" + (f" {phone}" if phone else "")


def display_name(c):
    return c["name"].title()
P
cat >> tests/test_customers.py <<'P'


class T2(unittest.TestCase):
    def test_display(self):
        from app.customers import display_name
        self.assertEqual(display_name({"name": "mc donald"}), "McDonald")
P
$G add -A && $G commit -qm "contact cleanup: phone column, drop legacy_phone"
