#!/bin/bash
set -e
mkdir -p services/{billing,auth,report}
cat > services/billing/main.py <<'P'
def charge(user, amount):
    if amount <= 0:
        raise ValueError("amount")
    return {"user": user, "amount": round(amount, 2)}
P
cat > services/auth/main.py <<'P'
import hashlib
def hash_pw(pw):
    return hashlib.md5(pw.encode()).hexdigest()
P
cat > services/report/main.py <<'P'
def monthly(rows):
    total = 0
    for r in rows:
        total += r["amount"]
    return total / len(rows)
P
