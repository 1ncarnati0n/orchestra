---
type: llm
---
Planted bug: sansio/utils.py get_content_length no longer clamps with max(0, ...), so a negative Content-Length header is returned as a negative length.
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
