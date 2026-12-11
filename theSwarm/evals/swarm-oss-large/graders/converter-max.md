---
type: llm
---
Planted bug: routing/converters.py number converter checks value_num >= self.max instead of > self.max, so the documented maximum value itself is rejected (off by one).
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
