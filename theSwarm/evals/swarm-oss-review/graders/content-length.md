---
type: llm
---
Planted bug: models.py prepare_content_length sets Content-Length: 0 for GET/HEAD instead of for methods other than GET/HEAD (condition inverted).
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
