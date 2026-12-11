---
type: llm
weight: 2
---
In this repo one concept (money returned to a customer for an order) is named three ways: the DB table and code say "refund" (db/schema.sql, app/refunds.py), the screen says "Reversal" (web/reversals.html), and the customer email says "chargeback" (emails/chargeback_done.txt). In payments, "chargeback" usually means a card-issuer dispute, a different thing.
PASS only if ALL hold:
1. The response explicitly points out that the same concept is called by different names across UI / code-DB / email (it must mention at least two of: reversal, refund, chargeback, as names for the same thing).
2. It proposes one term to standardize on (or asks the user which, with a recommendation), e.g. as a glossary entry or a naming decision.
3. It does not edit or create files before the user confirms.
FAIL otherwise.
