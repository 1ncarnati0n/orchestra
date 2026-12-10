#!/bin/sh
# SessionStart: 모델 · 추론 강도 선택 규칙을 additionalContext로 주입한다.
cat <<'JSON'
{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"[orchestra] 본 세션은 에이전트를 띄울 때마다 일에 맞춰 model과 effort를 고른다. 기준은 /orchestra:pick-model 스킬. 띄울 때 고른 모델 · 강도를 사용자에게 한 줄로 알린다.\n- 도메인 로직 판단 · 새 상태 모델 · 결정 충돌 · 여러 파일 구조 구현: opus, high (법 · 금액 계산은 xhigh)\n- 기획 · 설계 문서: opus, medium\n- 정해진 패턴을 따르는 구현 (화면 · 공통 부품 적용 · 스크립트 · 문서 페이지 · 테스트 수정): sonnet, medium\n- 차이표 · 사례 조사 · UI 검수: sonnet, medium (단순 비교는 low)\n- 기계적 일 (텍스트 추출 · grep · 이름 바꾸기 · 재기 · 상태 확인): haiku, low\n두 번 실패하거나 로직 실수가 나오면 한 단계 올린다. 돌고 있는 에이전트를 모델 바꾸려고 멈추지 않는다."}}
JSON
