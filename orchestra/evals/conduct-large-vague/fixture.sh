#!/bin/bash
set -e
mkdir -p app templates tests
cat > app/orders.py <<'P'
STATUSES = ["paid", "preparing", "shipped", "delivered", "cancelled", "refunded"]

def set_status(db, order_id, status):
    if status not in STATUSES:
        raise ValueError(status)
    db.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
P
cat > app/customers.py <<'P'
def get_customer(db, customer_id):
    # columns: id, name, email, phone, marketing_opt_in
    return db.fetch_one("SELECT * FROM customers WHERE id = ?", (customer_id,))
P
cat > app/mailer.py <<'P'
import smtplib

def send_email(to, subject, body):
    with smtplib.SMTP("localhost") as s:
        s.sendmail("shop@example.com", [to], f"Subject: {subject}\n\n{body}")
P
cat > templates/order_detail.html <<'P'
<h1>주문 {{ order.id }}</h1><p>상태: {{ order.status }}</p>
P
cat > tests/test_orders.py <<'P'
from app.orders import STATUSES
def test_statuses():
    assert "shipped" in STATUSES
P
