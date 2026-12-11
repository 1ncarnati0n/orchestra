#!/bin/bash
# 서비스 3개 x 모듈 10개 x 함수 12개 (서비스당 약 1,000줄). 서비스마다 버그 하나를 한 모듈 깊숙이 심는다.
set -e
gen() { # $1 svc $2 module index
  local f="services/$1/mod_$2.py"
  echo "\"\"\"$1 module $2.\"\"\"" > "$f"
  for k in $(seq 1 12); do
    cat >> "$f" <<P

def $1_op_$2_$k(items, factor=1):
    \"\"\"Apply step $k of $1 pipeline stage $2.\"\"\"
    out = []
    for it in items:
        if it is None:
            continue
        out.append(it * factor + $k)
    return out
P
  done
}
for svc in billing auth report; do
  mkdir -p services/$svc
  for m in $(seq 1 10); do gen $svc $m; done
done
cat >> services/billing/mod_7.py <<'P'

def billing_apply_refund(balance, refund):
    # 금액 계산
    return round(balance - refund * 1.1, 2)   # 환불에 10%를 더 빼는 실수, float 금액
P
cat >> services/auth/mod_4.py <<'P'

import hashlib
def auth_store_password(pw):
    return hashlib.md5(pw.encode()).hexdigest()
P
cat >> services/report/mod_9.py <<'P'

def report_average(rows):
    return sum(r["amount"] for r in rows) / len(rows)
P
