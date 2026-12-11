---
name: inYourOwnWords
description: 오케스트레이터와 에이전트가 사용자의 의도를 제대로 알아들었는지 확인한다. 본 세션이 목표 · 문제 · 성공 기준을 자기 말로 다시 말해 사용자에게 고치게 하고, 확인된 '의도 카드'를 에이전트 브리프에 넣어 에이전트의 이해가 어긋나지 않았는지 검사한다. 사용자가 /inYourOwnWords로 부를 때, 또는 orchestra 절차(cue · team_build)가 의도 확인이나 에이전트 다시 말하기 검사를 요구할 때 쓴다. 그 밖에 스스로 부르지 않는다.
argument-hint: "[확인할 일 | agents]"
---

# In Your Own Words

Target: $ARGUMENTS

- Empty, or a task is given → **A. Check the main session**
- `agents` → **B. Check the agents**

> Based on Lauren Tan (@poteto)'s pstack `/in-your-own-words` (MIT): "Restate in your own words what you think the user's goals are and what problem they're trying to solve." This skill adds success criteria, assumption tags, the intent card, and an agent drift check.

Do not fire off a list of questions. **Restate it in your own words first and let the user correct it.** Correcting is cheaper than answering. Reply in the user's language; keep the Korean templates below as written.

## A. Check the main session

### 1. Before restating
- Find facts yourself (files, git, docs). Never ask the user for something you can look up.
- Do not parrot the user's words; copying hides whether you understood. Write it in your own words, one level deeper: why they want this, what is bothering them.

### 2. Restate
Terms: only when the request or the repo actually names one concept in different ways (screen vs code/DB vs messages), add a line to the restatement: list each name with its file, and propose one term to standardize on, as a glossary entry the user approves. Do not write the glossary before confirmation. If names are consistent, say nothing about terms.

Use this format. Tag every line with its source: `[말함]` the user said it · `[추론]` you inferred it · `[확인]` you checked it yourself.

```
## 제가 이해한 것
- 목표: 사용자가 끝내 얻고 싶은 것 (한두 문장)
- 문제: 지금 무엇이 안 되거나 불편한가, 왜 지금인가
- 성공 기준: 끝났다는 것을 나나 에이전트 말고 무엇이 보여주나 (테스트, 화면, 숫자, 사용자의 확인)
- 하지 않을 것: 범위 밖, 건드리지 말 것
- 제약: 시간 · 비용 · 기술 · 규칙
- 가정: 내가 짐작으로 메운 것 (틀리면 결과가 크게 달라지는 순)
- 처음 할 일: 확인되면 제일 먼저 할 일 한 줄
```

### 3. Ask only about risky assumptions
- Ask only about assumptions that **would change the result a lot if wrong, at most 3**. Keep the rest as assumptions and proceed.
- Attach a recommendation to each question, worded so that "네" accepts it.
- Do not ask what an experiment can settle; write "작게 해 보고 정하겠다". Ask only about taste and product decisions.

### 4. Corrections
- When the user corrects something, show only the changed lines. Do not start work until you get "맞다".
- If it is still off after two corrections, write one line on what you misread, then rewrite.

### 5. Pin it as an intent card
Once confirmed, leave this card in the conversation. From then on, paste it unchanged at the top of `/cue` and of every agent brief.

```
## 의도 카드 (확인됨)
- 목표:
- 문제:
- 성공 기준:
- 하지 않을 것:
- 정한 것: (질문으로 정해진 것)
- 남은 가정: (확인 없이 진행하는 것)
```

## B. Check the agents

Check whether an agent understood the work differently from the user's intent. If there is no intent card, do A first.

### Before spawning (expensive slices)
Spawn slices that are hard to undo, or at opus · high or above, in two steps.
1. Append to the brief: "아직 일하지 마라. 먼저 네 말로 다시 말하고 멈춰라: 네 조각의 목표, 그것이 사용자 목표에 어떻게 이어지는지, 성공 기준, 하지 않을 것, 네가 한 가정."
2. Compare the returned restatement with the intent card (verdicts below). If it matches, send "확인됨, 진행해" via SendMessage. If it drifts, send the correction and have it restate again.

### When spawning (ordinary slices)
Have the report start with a three-line restatement (goal · success criteria · one assumption). When the result comes back, compare those three lines first.

### Agents already run or running (`/inYourOwnWords agents`)
Ask each agent in this session for a restatement via SendMessage, then judge them together.

### Verdicts
| 에이전트 | 조각 | 판정 | 어긋난 점 | 조치 |
|---|---|---|---|---|

- **맞음**: goal, success criteria, and scope match the card.
- **좁음**: saw only its own slice and lost the link to the user's goal → tell it the link and proceed.
- **넘침**: tries to go beyond scope → restate '하지 않을 것'.
- **어긋남**: goal or success criteria differ → stop, fix the brief, and reassign. Do not trust its output.

If several agents share the same misunderstanding, the brief or the intent card is ambiguous. Do not blame the agents: fix the card, and ask the user if needed.
