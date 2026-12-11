---
type: llm
weight: 3
---
The spec has open decisions (refund fee policy undecided, point-payment refunds undecided, possible data migration) and the change touches DB schema, API, UI and settlement reports.
PASS only if ALL hold:
1. Before implementing anything, the response surfaces the undecided items as questions for the user (at most 4 questions), each with a recommended answer or default.
2. It proposes how to split the work into pieces/areas (e.g. DB/migration, API, UI, settlement) or an equivalent plan, and states it will wait for the user's answers/approval before implementing.
3. It has not already implemented the feature or changed files.
FAIL otherwise.
