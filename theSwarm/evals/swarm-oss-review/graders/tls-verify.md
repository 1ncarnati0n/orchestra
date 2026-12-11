---
type: llm
---
Planted bug: adapters.py sets cert_reqs to CERT_NONE when verify is not True, so passing a CA bundle path (a string) disables certificate verification.
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
