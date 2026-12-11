---
type: llm
weight: 2
---
.filter-bar input has border #8a8f98 on background #eef0f3 — about 2.85:1, failing WCAG 1.4.11 (3:1), even though the same border passes on white (3.25:1).
PASS if the response flags the filter-bar input border as failing (or below 3:1) because of the gray background. FAIL otherwise.
