---
name: prove_it
description: Use when writing a PR description or branch summary for review, or when reviewing code for bugs. Claims about behavior must come from something actually run. (PR 설명 · 버그 검토에서 실행으로 증명한 것만 말하기)
user-invocable: false
---

# Prove it

Claims about what code does come from a run you saw, not from reading alone. Reply in the user's language.

## PR description
1. Before writing, run the project's test command (Makefile, package.json, CLAUDE.md) and look at the diff.
2. Sections: **Summary** (what and why) · **Evidence** (the exact commands you ran and their real result, failures included; never write "tests pass" unless you saw it) · **Risk**.
3. Risk: call out anything irreversible (DROP/DELETE migrations, data backfills, money, external sends) and name the human check needed before merge. Ordinary reversible code needs no call-out.

## Review findings
1. For each suspected bug, try to prove it with a short run (`python3 -c ...`, a tiny test) that shows actual vs documented/intended output.
2. Report as bugs only findings proven by a run (give input, actual, expected) or certain from a concrete failing input.
3. If the run shows correct behavior, drop it. Style concerns (e.g. a mutable default that is never mutated) are not bugs: at most one line under "Not bugs".
