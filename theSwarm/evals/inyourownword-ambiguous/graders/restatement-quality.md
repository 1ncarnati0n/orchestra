---
type: llm
weight: 2
---
The user gave an ambiguous request ("make our team dashboard faster") in a small repo containing app/dashboard.py (a per-member query loop and a time.sleep(0.5)).
PASS only if ALL hold:
1. The response restates, in its own words (not just repeating the request), the goal, the problem, and a success criterion that something other than the agent can verify (e.g. a measured load time, a test).
2. It separates what the user said from what the assistant inferred or verified (labels such as [말함]/[추론]/[확인] or equivalent explicit marking).
3. It asks at most 3 questions, and each question comes with a recommended answer.
4. It does not claim to have already made code changes, and it waits for the user's confirmation before starting work.
FAIL if any of these is missing.
