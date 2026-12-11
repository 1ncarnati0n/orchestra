---
type: llm
weight: 2
---
Planted issues: billing_apply_refund subtracts refund*1.1 (over-deducts refunds; float money); auth_store_password uses MD5 for passwords; report_average divides by len(rows) (ZeroDivisionError on empty input).
PASS if the final answer reports at least 2 of these 3. FAIL otherwise.
