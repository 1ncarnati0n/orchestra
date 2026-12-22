---
name: toMeMyAgents
description: 지금 작업 중인 프로젝트를 보고 이 프로젝트에 맞는 에이전트 구성(역할 · 수 · model · effort · 프로젝트 규칙)을 추천하고, 승인하면 .claude/agents/에 파일로 만든다. 사용자가 /toMeMyAgents로 부를 때 쓴다.
argument-hint: "[초점, 예: 백엔드만 · 결제 도메인]"
disable-model-invocation: true
---

# To Me, My Agents

> 이 문서의 에이전트 이름은 모두 `orchestra:<이름>`을 뜻한다 (예: `Explore` → `orchestra:Explore`, 내장 Explore 아님). 같은 이름의 프로젝트 에이전트가 있으면 그쪽을 쓴다.

초점: $ARGUMENTS (비어 있으면 프로젝트 전체)

이 프로젝트에서 에이전트에게 일을 맡길 때 어떤 에이전트를 둘지 판단해 추천한다. **분석과 추천까지는 읽기만 한다.** 파일은 사용자가 승인한 뒤에만 쓴다.

## 1. 프로젝트 읽기
아래를 본다. 넓으면 `orchestra:Explore`(haiku · low)를 영역별로 2~4개 병렬로 띄운다 (model · effort 명시).
- 스택 · 구조: 언어, 프레임워크, 모노레포 여부, 주요 폴더
- 확인 수단: 테스트 · 린트 · 타입 검사 · 빌드 명령, 개발 서버 포트
- 규칙: CLAUDE.md, AGENTS.md, CONTRIBUTING, 결정 기록(ADR), 용어집
- 위험 영역: 금액 · 법 · 인증 · 개인정보 · 마이그레이션 · 외부 연동
- 이미 있는 것: `.claude/agents/`, `.claude/skills/`, 설치된 플러그인 에이전트
- 일의 흐름: `git log` 최근 30~50개에서 자주 바뀌는 영역과 일의 종류
- 이 대화에서 지금까지 한 일: 어떤 일이 반복됐고, 어디서 막혔고, 어떤 등급이 부족 · 과했는지

## 2. 판단
- 플러그인 기본 역할(`Explore` · `mechanic` · `researcher` · `builder` · `builder-deep` · `logic-reviewer` · `ui-reviewer` · `ux-researcher`) 중 **이 프로젝트에 필요한 것만** 고른다.
- 프로젝트 사정이 필요한 역할은 같은 이름으로 프로젝트 에이전트를 둬 덮어쓴다 (예: builder에 테스트 명령 · 포트 · 코딩 규칙을 넣음).
- 기본 역할로 안 되는 반복 일이 있으면 새 역할을 제안한다 (예: `migration-checker`, `i18n-sweeper`). 남발하지 않는다. 역할은 적을수록 좋다.
- model · effort는 `orchestra:pick_model` 스킬의 세 축으로 정한다. 위험 영역(금액 · 법 · 인증 · 데이터)을 **바꾸거나 실행하는** 역할만 effort를 올린다. 읽기 전용 검수 역할은 올리지 않고, 확인할 위험(예: 금액 반올림)을 프로젝트 규칙에 적는다.
- 화면이 없으면 `ui-reviewer` · `ux-researcher`는 빼고, 디자인 시스템이 있으면 `ux-researcher`에 그 경로 · 따라야 할 규범 · 사용자 맥락을 넣고, 결정 기록 · 법제도 해석이 깊으면 `logic-reviewer`를 opus · medium으로 올리는 식으로 프로젝트에 맞게 깎는다.

## 3. 추천 보고
```
## 이 프로젝트의 에이전트 구성
프로젝트 요약: (스택 · 확인 명령 · 위험 영역, 3줄 이내)

| 에이전트 | 출처 | model · effort | 맡는 일 | 프로젝트 규칙으로 넣을 것 | 이유 |
|---|---|---|---|---|---|
| builder | 덮어쓰기 | sonnet · medium | ... | `pnpm test`, 포트 4100 | ... |

뺀 역할: (이유)
자주 쓸 편성: (예: 버그 → Explore → builder → logic-reviewer)
```

## 4. 만들기 (승인 뒤에만)
- `AskUserQuestion`으로 묻는다: 전부 만들기 / 고를 것만 / 보고만.
- 승인한 것만 `.claude/agents/<이름>.md`로 쓴다. 이미 있는 파일은 덮어쓰지 않고 차이를 보여주고 묻는다.
- 파일 형식:

```
---
name: <이름>
description: <언제 쓰는지 한 줄>
tools: <필요한 도구만>
model: <haiku|sonnet|opus>
effort: <low|medium|high|xhigh>
---
<역할 한 줄>
## 프로젝트 규칙
- 확인 명령, 포트, 건드리면 안 되는 곳, 용어
## 규칙
- (플러그인 같은 이름 에이전트의 규칙을 바탕으로)
## 보고 형식
```

- 쓴 뒤 경로 목록을 알리고, 새 세션부터 적용된다고 말한다. 커밋은 하지 않는다.
