#!/bin/bash
set -e
mkdir -p app tests db
cat > Makefile <<'P'
test:
	python3 -m unittest discover -s tests -q
P
cat > db/schema.sql <<'P'
CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT NOT NULL, name TEXT NOT NULL);
P
cat > app/__init__.py <<'P'
P
cat > app/users.py <<'P'
FIELDS = ("id", "name", "email")


def load_user(row):
    """row is a tuple straight from `SELECT * FROM users`."""
    return dict(zip(FIELDS, row))
P
cat > app/notify.py <<'P'
import re

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$")
SENT = []


def send_welcome(user):
    to = user["email"]
    if not EMAIL.match(to):
        raise ValueError(f"invalid email: {to!r}")
    SENT.append((to, f"Welcome, {user['name']}!"))
P
cat > tests/test_notify.py <<'P'
import unittest

from app import notify
from app.users import load_user


class T(unittest.TestCase):
    def test_welcome(self):
        notify.SENT.clear()
        user = load_user((1, "kim@shop.test", "Kim"))
        notify.send_welcome(user)
        self.assertEqual(notify.SENT, [("kim@shop.test", "Welcome, Kim!")])
P
