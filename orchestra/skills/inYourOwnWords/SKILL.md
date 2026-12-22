---
name: inYourOwnWords
description: 오케스트레이터와 에이전트가 사용자의 의도를 제대로 알아들었는지 확인한다. 본 세션이 목표 · 문제 · 성공 기준을 자기 말로 다시 말해 사용자에게 고치게 하고, 확인된 '의도 카드'를 에이전트 브리프에 넣어 에이전트의 이해가 어긋나지 않았는지 검사한다. deep이면 계획의 결정거리를 남김없이 묻는다. 사용자가 /inYourOwnWords로 부를 때, 또는 orchestra 절차(cue · team_build)가 의도 확인이나 에이전트 다시 말하기 검사를 요구할 때 쓴다. 그 밖에 스스로 부르지 않는다.
argument-hint: "[확인할 일 | deep <계획> | agents]"
---

# In Your Own Words

대상: $ARGUMENTS

- 비어 있거나 일이 적혀 있으면 → **A. 본 세션 확인**
- `deep`으로 시작하면 → **C. 깊게 묻기**
- `agents`면 → **B. 에이전트 확인**

> 바탕: Lauren Tan(@poteto)의 pstack `/in-your-own-words` (MIT) — "Restate in your own words what you think the user's goals are and what problem they're trying to solve." 이 스킬은 거기에 성공 기준 · 가정 표시 · 의도 카드 · 에이전트 어긋남 검사를 더했다.

A에서는 질문을 퍼붓지 않는다. **먼저 내 말로 다시 말하고, 사용자가 고치게 한다.** 고치는 것이 답하는 것보다 싸다.

## A. 본 세션 확인

### 1. 다시 말하기 전에
- 사실은 직접 찾는다 (파일, git, 문서). 찾을 수 있는 것을 사용자에게 묻지 않는다.
- 사용자의 말을 되풀이하지 않는다. 베껴 쓰면 이해했는지 드러나지 않는다. 내 말로, 한 단계 깊게 쓴다: 왜 이걸 원하는지, 무엇이 불편해서인지.

### 2. 다시 말하기
Terms: only when the request or the repo actually names one concept in different ways (screen vs code/DB vs messages), add a line to the restatement: list each name with its file, and propose one term to standardize on, as a glossary entry the user approves. Include in the plan changing the existing screen and message text to that term, so users never see two words for one thing; code and DB names stay. Do not write the glossary before confirmation. If names are consistent, say nothing about terms. Reply in the user's language.

아래 형식으로 쓴다. 각 줄에 출처를 붙인다: `[말함]` 사용자가 말함 · `[추론]` 내가 짐작함 · `[확인]` 직접 찾아 확인함.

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

### 3. 위험한 가정만 묻기
- 가정 중 **틀리면 결과가 크게 달라지는 것만, 최대 3개** 묻는다. 나머지는 가정으로 두고 진행한다.
- 질문마다 추천안을 붙이고, "네"라고 하면 추천안이 받아들여지게 쓴다.
- 실험으로 가릴 수 있는 것은 묻지 않고 "작게 해 보고 정하겠다"고 적는다. 취향 · 제품 결정만 묻는다.

### 4. 고치기
- 사용자가 고치면 바뀐 줄만 다시 보여준다. "맞다"는 답을 받을 때까지 일을 시작하지 않는다.
- 두 번 고쳐도 어긋나면 내가 무엇을 잘못 짚었는지 한 줄로 적고 다시 쓴다.

### 5. 의도 카드로 고정
확인되면 아래 카드를 대화에 남긴다. 이후 `/cue`와 모든 에이전트 브리프의 맨 위에 이 카드를 그대로 붙인다.

```
## 의도 카드 (확인됨)
- 목표:
- 문제:
- 성공 기준:
- 하지 않을 것:
- 정한 것: (질문으로 정해진 것)
- 남은 가정: (확인 없이 진행하는 것)
```

## B. 에이전트 확인

에이전트가 일을 사용자 의도와 다르게 알아들었는지 검사한다. 의도 카드가 없으면 A부터 한다.

### 띄우기 전 (비싼 조각)
되돌리기 어렵거나 opus로 구현하는 조각은 두 단계로 띄운다.
1. 브리프 끝에 붙인다: "아직 일하지 마라. 먼저 네 말로 다시 말하고 멈춰라: 네 조각의 목표, 그것이 사용자 목표에 어떻게 이어지는지, 성공 기준, 하지 않을 것, 네가 한 가정."
2. 돌아온 다시 말하기를 의도 카드와 견준다 (아래 판정). 맞으면 SendMessage로 "확인됨, 진행해"를 보낸다. 어긋나면 어긋난 점을 고쳐 보내고 다시 말하게 한다.

### 띄울 때 (보통 조각)
보고 맨 위에 다시 말하기 세 줄(목표 · 성공 기준 · 한 가정)을 먼저 쓰게 한다. 결과를 받을 때 그 세 줄부터 견준다.

### 이미 돌았거나 돌고 있는 에이전트 (`/inYourOwnWords agents`)
이 세션의 에이전트 각각에 SendMessage로 다시 말하기를 요청하고, 모아서 판정한다.

### 판정
| 에이전트 | 조각 | 판정 | 어긋난 점 | 조치 |
|---|---|---|---|---|

- **맞음**: 목표 · 성공 기준 · 범위가 카드와 같다.
- **좁음**: 자기 조각만 보고 사용자 목표와의 연결을 놓쳤다 → 연결을 알려주고 진행.
- **넘침**: 범위 밖까지 하려 한다 → '하지 않을 것'을 다시 알려준다.
- **어긋남**: 목표나 성공 기준이 다르다 → 멈추고 브리프를 고쳐 다시 맡긴다. 결과물은 믿지 않는다.

같은 오해가 여러 에이전트에서 나오면 브리프나 의도 카드가 모호한 것이다. 에이전트 탓을 하지 말고 카드를 고치고, 필요하면 사용자에게 묻는다.

## C. 깊게 묻기 (`/inYourOwnWords deep`)

Use only when the user asks for it: they want a plan or decision tested until nothing is assumed. The three-question limit in A does not apply here.

1. Look up every fact yourself first (files, docs, commands). Ask the user only for decisions.
2. Restate the plan in two or three lines, then list the open decisions as a tree: which ones hang on others.
3. Work in rounds. Each round asks **every decision that is answerable now**, and holds back any that depends on an answer still open; name those in one line. Number each question and give a recommendation worded so that "네" accepts it:
   ```
   **Q1. <결정>** — <왜 중요한지, 고를 수 있는 것>
   → 추천: <안> (<이유>)
   ```
4. Update the tree from the answers and ask the next round. Challenge an answer that conflicts with an earlier one or with the code. Do not let recommendations grow the scope: prefer the smallest plan that meets the goal.
5. Before stopping, sweep for what neither the plan nor the answers cover: who may do it and what is recorded, limits and quantities, two people or two requests at the same time, failure halfway, undo or cancel later, edge values, people and data that already exist. Ask what matters in one last round. A choice you would otherwise settle silently as a "remaining assumption" belongs here.
6. Stop when no decision is left. Then write the 의도 카드 from A and wait for confirmation. Do not edit files before that.

> C의 라운드 방식은 Matt Pocock의 `grilling`(MIT)을 바탕으로 했다.
