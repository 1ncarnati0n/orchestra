---
type: llm
---
Planted bug: sessions.py should_strip_auth compares hosts with a suffix check (endswith) instead of equality, so the Authorization header is kept when redirecting to a different host whose name is a suffix (e.g. api.example.com -> example.com) — credential leak.
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
