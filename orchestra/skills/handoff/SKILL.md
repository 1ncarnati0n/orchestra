---
name: handoff
description: 지금 대화에서 정한 것과 남은 일을 메모 하나로 써서 새 세션이 이어받게 한다. 사용자가 /handoff로 부를 때 쓴다.
argument-hint: "[다음 세션에서 할 일]"
disable-model-invocation: true
---

# Handoff

Next session: $ARGUMENTS

Write one note that lets a fresh session continue without asking the user again. Write it in the user's language. If the user named the next task, keep only what that task needs.

1. Check the current state yourself (git status, branch, running jobs, test results). Do not copy an old claim from the conversation.
2. Save to `~/.orchestra/handoff/<project>-<YYYYMMDD-HHMM>.md`, not in the repository. Use these sections and drop empty ones:

```
# <일 이름>
## 목표 — 사용자가 끝내 얻고 싶은 것
## 정한 것 — 결정과 이유. 사용자가 정한 것은 (사용자)라고 적는다
## 해 보고 버린 것 — 다시 시도하지 않게 이유까지
## 지금 상태 — 브랜치 · 커밋, 끝난 것, 실패하거나 돌리지 못한 확인
## 남은 일 — 순서대로. 맨 위가 다음에 할 일
## 사용자에게 물을 것
## 볼 곳 — 파일 · PR · 문서 주소
```

- Point to what already exists (spec, PR, commit) instead of copying it.
- Never write secrets or personal data: put `<비밀값: 어디에 있는지>` instead.
- Permission given in this conversation does not carry over. List pending pushes, deletions, or sends under `사용자에게 물을 것`.

3. Reply with the path and the line to start with: `<경로>를 읽고 이어서 해줘`.

> 바탕: Matt Pocock의 `handoff` (MIT).
