#!/bin/sh
# SessionStart: 지휘 규칙의 요지만 넣는다. 기준표 원본은 skills/pick_model/SKILL.md 한 곳에 둔다.
cat <<'JSON'
{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"[orchestra] 에이전트를 띄울 때마다 model과 effort를 둘 다 명시해 지정한다(기본값에 맡기지 않는다). 기준은 orchestra:pick_model 스킬(에이전트를 띄우기 전에 연다): 판단량으로 model, 틀렸을 때 비용과 검증 쉬움으로 effort를 정한다. 실패하면 원인(잘못 알아들음 · 추론 부족 · 맥락 부족 · 도구)부터 가린다. 띄울 때 고른 모델 · 강도를 사용자에게 한 줄로 알린다. UX를 제안 · 검토할 때는 에이전트든 본 세션이든 orchestra:ux_verify를 열고, 근거가 없는 것은 사용자 시험 계획으로 낸다."}}
JSON
