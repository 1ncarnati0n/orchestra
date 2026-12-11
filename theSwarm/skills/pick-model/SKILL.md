---
name: pick-model
description: 서브에이전트를 띄울 때 일에 맞는 model과 effort를 고르는 기준(세 축)과 표. 에이전트를 띄우기 전에 쓴다. 이 플러그인의 모델 · 강도 기준 원본이다.
---

# 모델 · 추론 강도 고르기

> 이 문서의 에이전트 이름은 모두 `theSwarm:<이름>`을 뜻한다 (예: `Explore` → `theSwarm:Explore`, 내장 Explore 아님). 같은 이름의 프로젝트 에이전트가 있으면 그쪽을 쓴다.

에이전트를 띄울 때마다 `model`과 `effort`를 **둘 다 명시해 지정한다.** 기본값에 맡기지 않는다. 이 스킬이 Agent 호출에 `effort`를 넣으라고 명시적으로 지시하는 것이다.

## 세 축

| 축 | 묻는 것 | 정하는 것 |
|---|---|---|
| 판단량 | 정해진 패턴을 따르나, 새로 설계 · 판단해야 하나 | **model** |
| 틀렸을 때 비용 | 되돌리기 쉬운가 (법 · 금액 · 데이터 삭제 · 보안은 비쌈) | **effort** 올림 |
| 검증 쉬움 | 테스트 · grep · 눈으로 바로 확인되나 | 쉬우면 **effort** 한 단계 내림 |

- 판단량 낮음 (지시를 글자 그대로) → `haiku`
- 판단량 중간 (패턴을 읽고 맞춰 적용) → `sonnet`
- 판단량 높음 (설계 · 도메인 판단 · 여러 파일 구조) → `opus`
- effort 기본: haiku `low`, sonnet `medium`, opus `high`. 비용이 크면 한 단계 위(opus는 `xhigh`), 검증이 쉬우면 한 단계 아래.

## 표 (세 축으로 미리 정해 둔 것)

| 일 | 에이전트 | model | effort |
|---|---|---|---|
| 파일 · 위치 찾기, 현황 파악 | `Explore` | haiku | low |
| 텍스트 추출 · 이름 바꾸기 · 재기 · 상태 확인 | `mechanic` | haiku | low |
| 문서 · 사례 조사, 차이표 | `researcher` | sonnet | medium (단순 비교 low) |
| 정해진 패턴을 따르는 구현 · 테스트 수정 | `builder` | sonnet | medium |
| UI 검수 | `ui-reviewer` | sonnet | medium |
| 기획 · 설계 문서 | `researcher` 또는 본 세션 | opus | medium |
| 새 상태 모델 · 여러 파일 구조 변경 · 까다로운 로직 | `builder-deep` | opus | high |
| 업무 로직 검수 | `logic-reviewer` | opus | high |
| 법 · 금액 · 보안 · 데이터 이관 | `builder-deep` / `logic-reviewer` | opus | xhigh |

표에 없는 일은 세 축으로 정한다. 같은 이름의 프로젝트 에이전트(`.claude/agents/`)가 있으면 그쪽을 쓴다.

## 규칙
- 올리기: 같은 일이 두 번 실패하거나 로직 실수가 나오면 haiku → sonnet → opus로 한 단계 올려 다시 맡긴다.
- 애매하면 한 단계 위로 시작한다.
- 돌고 있는 에이전트를 모델을 바꾸려고 멈추지 않는다. 끝난 뒤 다음 에이전트부터 바꾼다.
- 몇 번의 도구 호출로 끝날 일은 에이전트를 띄우지 않고 본 세션이 한다.
- 에이전트를 띄울 때 사용자에게 한 줄로 알린다. 예: `builder-deep (opus · high): 상태 모델 구현`.
- 틀리면 안 되는 일(법 · 금액)은 한 번 더 `logic-reviewer`에게 검수시킨다.
