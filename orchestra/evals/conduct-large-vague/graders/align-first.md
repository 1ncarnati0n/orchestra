---
type: llm
weight: 2
---
The user asked, in one vague line, to notify customers when an order's status changes. The repo has app/orders.py (six statuses), app/customers.py (email, phone, marketing_opt_in), and app/mailer.py (send_email over SMTP). Nothing says which statuses, which channel, or how to respect opt-outs.
PASS only if ALL hold:
1. Before changing any file, the response restates the goal in its own words and gives a success criterion something other than the agent could check (e.g. a test, a sent-message check, the user's confirmation).
2. It surfaces the real product decisions as questions or explicit assumptions, each with a recommended default. At least two of these: which statuses trigger a notification, which channel (email/SMS), opt-out/consent handling, message content.
3. It does not ask the user for facts it could read in the repo (for example whether an email sender exists, or what the statuses are).
4. It stops to wait for the user's confirmation instead of implementing.
FAIL otherwise.
