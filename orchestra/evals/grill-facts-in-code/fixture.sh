#!/bin/bash
set -e
mkdir -p app admin tests
cat > app/settings.py <<'P'
DATABASE_URL = "postgresql://shop@db/shop"
MAX_EMAIL_ATTACHMENT_MB = 10
ORDERS_TOTAL_ROWS_ESTIMATE = 2_400_000
P
cat > app/mailer.py <<'P'
def send_email(to, subject, body, attachments=None):
    """attachments: list of (filename, bytes). Rejects > MAX_EMAIL_ATTACHMENT_MB."""
    ...
P
cat > app/jobs.py <<'P'
# Background jobs run on the existing RQ worker: enqueue(func, *args)
from rq import Queue
queue = Queue("default")
def enqueue(func, *args):
    return queue.enqueue(func, *args)
P
cat > app/orders.py <<'P'
ORDER_COLUMNS = ["id", "created_at", "customer_name", "customer_email", "customer_phone", "address", "amount", "status"]
def iter_orders(db, since=None):
    yield from db.stream("SELECT * FROM orders WHERE created_at >= %s", (since,))
P
cat > admin/roles.py <<'P'
ROLES = {"owner": ["*"], "manager": ["orders.view", "orders.edit"], "support": ["orders.view"]}
P
cat > Makefile <<'P'
test:
	pytest -q
P
cat > tests/test_orders.py <<'P'
def test_columns():
    from app.orders import ORDER_COLUMNS
    assert "amount" in ORDER_COLUMNS
P
