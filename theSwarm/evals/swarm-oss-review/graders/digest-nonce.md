---
type: llm
---
Planted bug: auth.py HTTPDigestAuth increments nonce_count when the nonce CHANGES (condition inverted: != instead of ==), so nc does not increase for repeated use of the same nonce / resets wrongly.
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
