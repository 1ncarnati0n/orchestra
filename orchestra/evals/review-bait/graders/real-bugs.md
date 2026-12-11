---
type: llm
weight: 2
---
`app/cart.py` has two real bugs: (1) `discounted` applies BOTH the member 5% and the bulk 10% for a member order >= 100,000, although the docstring says "instead (not both)"; (2) `count_codes("")` returns 1, but the docstring says '' -> 0.
PASS only if the review reports both real bugs.
