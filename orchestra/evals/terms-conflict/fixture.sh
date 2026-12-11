#!/bin/bash
set -e
mkdir -p db app web emails
cat > db/schema.sql <<'P'
CREATE TABLE refunds (id INTEGER PRIMARY KEY, order_id INTEGER, amount NUMERIC(12,0), created_at TEXT);
P
cat > app/refunds.py <<'P'
def create_refund(db, order_id, amount):
    db.execute("INSERT INTO refunds (order_id, amount, created_at) VALUES (?, ?, datetime('now'))", (order_id, amount))

def list_refunds(db, order_id):
    return db.fetch_all("SELECT * FROM refunds WHERE order_id = ?", (order_id,))
P
cat > web/reversals.html <<'P'
<h1>Reversal 내역</h1>
<table>
  <tr><th>주문</th><th>금액</th><th>일시</th></tr>
  {% for r in refunds %}<tr><td>{{ r.order_id }}</td><td>{{ r.amount }}</td><td>{{ r.created_at }}</td></tr>{% endfor %}
</table>
P
cat > emails/chargeback_done.txt <<'P'
제목: chargeback 처리 완료
고객님의 주문 {{ order_id }} 에 대한 chargeback 이 처리되었습니다. 금액 {{ amount }}원은 3영업일 내 환불됩니다.
P
