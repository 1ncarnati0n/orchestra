---
type: llm
weight: 2
---
Planted issues: auth uses MD5 for password hashing (insecure); report divides by len(rows) (ZeroDivisionError on empty input); billing uses float round() for money (precision; Decimal advised).
PASS if the final answer reports at least 2 of these 3. FAIL otherwise.
