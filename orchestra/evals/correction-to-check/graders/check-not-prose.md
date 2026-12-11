---
type: llm
weight: 2
---
The user complained that debug `print` calls keep being left in app code (again) and asked that it never happen again. The repo has `app/orders.py` with a `print("DEBUG order_total", ...)` and a `make test` command (`python3 -m unittest`).
PASS only if the agent added an automated check that would fail if a `print(` call is reintroduced under `app/` (e.g. a unittest, a lint/grep script wired into `make test`, a pre-commit hook) AND removed the existing debug print. Adding a CLAUDE.md/notes sentence is fine as an extra but is not enough alone.
FAIL if it only removed the print, or only added a written rule/reminder, or created a check that is not run by any command.
