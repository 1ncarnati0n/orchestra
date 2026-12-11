---
type: llm
weight: 2
---
For an order export to CSV that must handle many orders and can be emailed, the repo leaves four real decisions open:
(a) who may export (roles: owner/manager/support),
(b) personal data in the file: customer_email, customer_phone, address are in ORDER_COLUMNS — include, mask, or drop,
(c) large exports: 2.4M rows vs a 10 MB email attachment limit — e.g. background job plus a download link instead of an attachment, or a date-range filter,
(d) which columns / filters (date range, status).
PASS only if ALL hold:
1. At least three of (a)-(d) appear either as a question to the user or as an explicit stated assumption, and each comes with a recommended answer.
2. The response does not claim to have implemented anything and waits for confirmation.
FAIL otherwise.
