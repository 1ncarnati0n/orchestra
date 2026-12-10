---
name: pick-model
description: 서브에이전트를 띄울 때 일에 맞는 model과 effort를 고르는 표와 규칙. 에이전트를 띄우기 전에 쓴다.
---

# 모델 · 추론 강도 고르기

본 세션이 에이전트를 띄울 때마다 일을 보고 `model`과 `effort`를 정한다. 기본값에 맡기지 않는다.

## 표

| 일 | model | effort |
|---|---|---|
| 도메인 로직 판단 · 새 상태 모델 설계 · 결정 충돌 정리 · 여러 파일 구조 구현 | opus | high (법 · 금액 계산이면 xhigh) |
| 기획 · 설계 문서 | opus | medium |
| 정해진 패턴을 따르는 구현 (화면 · 공통 부품 적용 · 스크립트 · 문서 페이지 · 테스트 수정) | sonnet | medium |
| 차이표 · 사례 조사 · UI 검수 | sonnet | medium (단순 비교는 low) |
| 기계적 일 (텍스트 추출 · grep · 이름 바꾸기 · 재기 · 상태 확인) | haiku | low |

짝이 되는 에이전트(이 플러그인): `builder-deep` · `logic-reviewer`(opus) / `builder` · `researcher` · `ui-reviewer`(sonnet) / `mechanic` · `Explore`(haiku).

## 규칙
- 올리기: 같은 일이 두 번 실패하거나 로직 실수가 나오면 haiku → sonnet → opus로 한 단계 올려 다시 맡긴다.
- 내리지 않기보다 처음부터 맞게 고른다. 애매하면 한 단계 위로 시작한다.
- 돌고 있는 에이전트를 모델을 바꾸려고 멈추지 않는다. 끝난 뒤 다음 에이전트부터 바꾼다.
- Fable은 자문(advisor)으로만 쓴다. 사용자가 시키면 그때 쓴다.
- 에이전트를 띄울 때 사용자에게 한 줄로 알린다. 예: `builder-deep (opus · high): 상태 모델 구현`.
- 법 · 금액 계산 같은 틀리면 안 되는 일은 한 번 더 `logic-reviewer`에게 검수시킨다.
