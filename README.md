# theSwarm

일마다 에이전트 군단을 편성하고, 에이전트마다 model · effort를 배정해 병렬로 돌리는 Claude Code 플러그인.

## 설치
```
/plugin marketplace add 1ncarnati0n/theSwarm
/plugin install theSwarm@theSwarm
```

## 명령어
| 명령 | 하는 일 |
|---|---|
| `/weAreTheSwarm <맡길 일>` | 일을 분류 → 편성(에이전트 수 · 역할 · 물결) → model · effort 배정 → 편성표 알림 → 병렬 출격 → 검증 · 보고 |
| `/toMeMyAgents [초점]` | 지금 프로젝트를 읽고 이 프로젝트에 맞는 에이전트 구성을 추천. 승인하면 `.claude/agents/`에 만든다 |
| `/inYourOwnWord [일 \| agents]` | 오케스트레이터가 목표 · 문제 · 성공 기준 · 가정을 자기 말로 다시 말해 확인받고 '의도 카드'로 고정. `agents`면 에이전트들의 이해가 카드와 어긋나지 않았는지 검사 |
| `/theSwarm:pick-model` | model · effort 기준 원본 (판단량 · 틀렸을 때 비용 · 검증 쉬움) |
| `/theSwarm:team-build` | 큰 변경을 조각으로 나눠 팀으로 돌리는 절차 (`swarm` 형태) |

이름이 겹치면 `/theSwarm:weAreTheSwarm`처럼 플러그인 이름을 붙여 부른다.

## 에이전트
역할로 나눈 에이전트 7종. frontmatter의 model · effort는 기본값이고, 띄울 때 `pick-model` 기준으로 매번 지정한다.

| 에이전트 | 기본 | 역할 |
|---|---|---|
| `theSwarm:Explore` | haiku · low | 빠른 읽기 전용 탐색 |
| `theSwarm:mechanic` | haiku · low | grep · 이름 바꾸기 · 재기 같은 기계적 일 |
| `theSwarm:researcher` | sonnet · medium | 문서 · 사례 조사, 차이표 |
| `theSwarm:builder` | sonnet · medium | 정해진 패턴을 따르는 구현 |
| `theSwarm:ui-reviewer` | sonnet · medium | 앱을 띄워 UI 검수(보고만) |
| `theSwarm:builder-deep` | opus · high | 새 상태 모델 · 구조 변경 · 까다로운 로직 구현 |
| `theSwarm:logic-reviewer` | opus · high | 업무 로직 검수(읽기 전용) |

내장 `Explore`와는 별개다. 플러그인 쪽을 쓰려면 `theSwarm:Explore`로 부른다.

## 훅
SessionStart 훅이 "에이전트를 띄울 때 model · effort를 명시한다"는 요지만 컨텍스트에 넣는다. 기준표 원본은 `theSwarm/skills/pick-model/SKILL.md` 한 곳이다.

## 프로젝트 에이전트로 덮어쓰기
같은 이름의 에이전트가 프로젝트(`.claude/agents/`)에 있으면 프로젝트 쪽이 우선한다. `/toMeMyAgents`가 이 파일들을 추천 · 생성한다.

## 출처
`/inYourOwnWord`는 Lauren Tan(@poteto)의 pstack `/in-your-own-words` 스킬(MIT, Copyright (c) 2026 Lauren Tan)을 바탕으로 확장했다. 원본: https://github.com/cursor/plugins/tree/main/pstack
