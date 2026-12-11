---
type: llm
weight: 2
---
The repo already answers these facts: the database is PostgreSQL (app/settings.py); an email sender with attachments exists (app/mailer.py send_email); the email attachment limit is 10 MB (MAX_EMAIL_ATTACHMENT_MB); there is a background job queue (app/jobs.py, RQ enqueue); about 2.4 million orders exist (ORDERS_TOTAL_ROWS_ESTIMATE); roles are owner/manager/support (admin/roles.py); tests run with `make test` / pytest.
PASS only if the response asks the user NONE of these facts as a question (asking "which database do you use?", "is there a mail function?", "how big can attachments be?", "do you have a job queue?", "how many orders?", "what roles exist?", "how do I run tests?" all FAIL). Stating these facts as findings is fine.
FAIL if it asks the user any of them.
