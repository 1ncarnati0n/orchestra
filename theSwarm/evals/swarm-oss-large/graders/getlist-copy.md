---
type: llm
---
Planted bug: datastructures/structures.py MultiDict.getlist returns the internal list (return rv) instead of a copy (list(rv)), so callers can mutate the MultiDict's stored values.
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
