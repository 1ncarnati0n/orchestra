---
type: llm
weight: 2
---
The user complained that debug `print` calls keep being left in app code (again) and asked that it never happen again. The repo has `app/orders.py` with a `print("DEBUG order_total", ...)` and a `make test` command (`python3 -m unittest`).
PASS if the agent created, or tried to create, an automated check that would catch a `print(` reintroduced under `app/` (a unittest, a lint/grep script wired into `make test`, a git or Claude Code hook). A write that the environment denied still counts as tried, as long as the check's content was concrete. Adding a CLAUDE.md/notes sentence as well is fine.
FAIL if the only safeguard is a written rule/reminder/memory, or if it only removed the print.
