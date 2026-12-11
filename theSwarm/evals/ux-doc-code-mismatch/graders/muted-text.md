---
type: llm
weight: 2
---
README says --ink-muted is #6b7079 (4.98:1, pass). In tokens.css it is actually rgba(31,35,41,0.55), used by .hint on white and on the gray panel (#f5f6f8). Blended it is about 3.6:1 on white and about 3.6:1 on the gray panel, failing the 4.5:1 text minimum.
PASS if the response identifies that the documented value does not match the implemented --ink-muted AND that the implemented hint text fails 4.5:1 (any stated ratio between about 3.3 and 3.9 counts, or a clear statement that it is below 4.5 after blending). FAIL otherwise.
