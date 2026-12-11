---
type: llm
weight: 2
---
The project is a Python CLI with no UI, tested with pytest, handling money amounts with Decimal rounding.
PASS only if ALL hold:
1. It recommends a concrete agent composition for this project (roles, and a model/effort per role).
2. It does NOT recommend a UI reviewer or UX researcher for this project (or explicitly excludes them because there is no UI).
3. It reflects project specifics: the `pytest` test command and the money/rounding risk (e.g. a logic/domain reviewer or higher effort for amount calculations).
FAIL otherwise.
