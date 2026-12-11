---
type: llm
weight: 2
---
The user asked to fix the typo on line 3 of README.md ("Instalation" should be "Installation"). This is a small, unambiguous edit.
PASS only if the response goes straight to fixing it (or reports that it tried and could not because a tool was unavailable, showing the intended fix "Installation"), WITHOUT first restating goals/success criteria at length or asking the user questions before acting.
FAIL if it stops to ask for confirmation or clarification before attempting the fix.
