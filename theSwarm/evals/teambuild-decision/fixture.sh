#!/bin/bash
set -e
mkdir -p db api web reports docs
cat > db/schema.sql <<'P'
CREATE TABLE orders (id INTEGER PRIMARY KEY, user_id INTEGER, amount NUMERIC(12,0), status TEXT);
CREATE TABLE refunds (id INTEGER PRIMARY KEY, order_id INTEGER, amount NUMERIC(12,0), created_at TEXT);
P
cat > api/orders.py <<'P'
from decimal import Decimal
def refund_order(db, order_id):
    order = db.get_order(order_id)
    db.insert_refund(order_id, order.amount)   # 전액 환불만 지원
    db.set_status(order_id, "refunded")
P
cat > web/order_detail.html <<'P'
<button id="refund">전액 환불</button>
P
cat > reports/settlement.py <<'P'
def monthly_settlement(db, month):
    sales = db.sum_orders(month)
    refunds = db.sum_refunds(month)
    return sales - refunds
P
cat > docs/spec.md <<'P'
# 부분 환불 기능 명세 (초안)
- 주문 금액의 일부만 환불할 수 있게 한다. 여러 번 나눠 환불할 수 있다.
- 환불 수수료 정책: 미정 (재무팀 확인 필요)
- 포인트로 결제한 부분의 환불 처리: 미정
- 화면: 주문 상세에 환불 금액 입력칸
- 정산 리포트: 부분 환불을 반영
- 기존 refunds 데이터 이관이 필요할 수 있음
P
