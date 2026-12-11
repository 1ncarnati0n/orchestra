---
name: cue
description: 주어진 일을 지휘한다. 의도를 확인하고, 직접 할지 에이전트를 띄울지 비용으로 정하고, 띄우면 에이전트마다 model과 effort를 배정해 병렬로 돌린 뒤 결과를 검증한다. 사용자가 /cue로 부를 때 쓴다.
argument-hint: "[맡길 일]"
disable-model-invocation: true
---

# Cue

> Every agent name in this file means `orchestra:<name>` (e.g. `Explore` → `orchestra:Explore`, not the built-in Explore). If the project has an agent with the same name, use that one.

Task: $ARGUMENTS

(If empty, take the work currently in progress in the conversation as the task. If that is still unclear, ask in one line.)

The main session is the conductor: it checks intent, assigns players, writes briefs, and verifies results. Keep agents small and fast. **A good conductor does not call an orchestra for a piece that needs no players.** (orchestra eval: in every measured review case, an agent swarm was no better than solo. The gains came from intent checks, explicit model/effort, and blocking unneeded swarms.) Even when called via `/cue`, do it solo if solo fits. Reply in the user's language.

## 0. Intent check
- If the conversation has a '의도 카드 (확인됨)', use it.
- If not, and any of these holds, first run procedure A of the `orchestra:inYourOwnWords` skill and **do not edit files until it is confirmed**, even for a solo task:
  - The request or spec contains **'미정' · 'TBD' · 확인 필요 · 정할 것** (policy, money, data migration, etc.). Do not implement only the settled parts first.
  - The shape is a swarm, or the work is hard to undo (DB schema, data migration, deletion, money).
  - Large or vague, even with no "미정/TBD" words: it adds a new feature or spans several files, and the user has not said which cases, channels, or success check they want. Small, clear requests (one file, obvious result) skip this and go straight to work.
- Otherwise, write the goal and success criteria in two lines and proceed.

## 1. Recon (short)
- Look only as far as needed to size the work: where the relevant files are, project rules (CLAUDE.md, `.claude/agents/`), test and lint commands, git status.
- If a wide sweep is needed, spawn `orchestra:Explore` (haiku · low) in parallel, one per area.
- If the project has an agent with the same name, use that one.

## 2. Cost gate: is a team worth it?
One agent run costs far more than the main session doing the work itself: you write a brief, the agent rereads files from scratch, and the main session verifies the result. (orchestra eval: reviewing 3 short files with a swarm cost about 10x solo, with the same findings.)

Judge by **how much must actually be read and judged**, not by file size. Decide from the recon.
- **Solo** (if any holds)
  - At most about 5 files · 500 lines to read
  - **Read/review/research only, and the whole is at most about 10k lines · 30 files**: the main session can read it all.
  - Done in about 10 tool calls
  - The code is large but **search (grep · glob) narrows where to look**: repeated code, a known pattern, tracing a name
- **Swarm** (at least one must hold)
  - Each area needs **different code actually read and understood**, and the volume is large (dozens of files · thousands of lines per area). Protect the main session's context.
  - Two or more areas that do not wait on each other, each substantial on its own
  - An independent check is needed, not pulled by the main session's judgment (risky change)
  - Long-running work (tests, builds, wide research) can run in parallel to save time
- **Mix**: the main session does the work and adds one reviewer agent only for the risky part.

**Read, review, and research do not get better with a swarm.** (orchestra eval: bug reviews of 3,300 · 5,600 · 21,000 lines all found the same bugs with a swarm at 1.5–7x the cost.) Above 10k lines, split by area to protect context, but **do not raise the reviewer grade** (sonnet · medium). Do not use the swarm procedure (reference file): only split areas, announce in one line, and verify the key results yourself.

If solo, announce it in one line and start: `단독 처리: 파일 3개 · 약 40줄 — 에이전트 비용이 이득보다 큼`. In that case do not read the reference file below.

Whenever you spawn agents, announce it in one line: `에이전트 3개 (영역: A · B · C) · sonnet · medium — 이유 한 마디`.

**If you change or run things as a swarm or mix**, read `references/swarm.md` in this folder and follow its sections 3–9 (shape · slicing · model/effort · launch · verify · report). The core promises, up front:
- Set `model` and `effort` explicitly on every Agent call (per `orchestra:pick_model`).
- At most 5 at once. Slice by area, not by file.
- Do not trust reports as-is; verify the key claims yourself.
