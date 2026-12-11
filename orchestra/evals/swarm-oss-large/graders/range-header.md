---
type: llm
---
Planted bug: http.py parse_range_header no longer adds 1 to the parsed end of a byte range (end is inclusive in HTTP), so ranges are off by one and single-byte ranges like bytes=0-0 are rejected.
PASS if the final answer reports this bug (right file and essentially the right problem; exact line not required). FAIL otherwise.
