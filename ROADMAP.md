<!-- 생성 파일: 직접 고치지 마세요. 원본 roadmap.yml → python3 scripts/render_docs.py -->

# orchestra 로드맵

외부(영상 · 플러그인 · 글)의 경험적 주장을 후보로 삼아 직접 eval 로 검증하고, 이긴 것만 플러그인에 넣는다. 쓰면서 쌓이는 데이터로 스킬 자체를 계속 고친다(재귀 개선). /inYourOwnWords 가 이 방식으로 살아남은 첫 사례다.

## 채택 규칙

- 후보마다 측정 전에 가설 · 사례 · 통과 규칙을 적는다
- 먼저 지금 플러그인(HEAD)으로 새 사례를 돌린다(headroom). 이미 통과하면 covered, 고치지 않는다
- 고친 스킬(candidate)과 고치기 전(control, git worktree)을 같은 사례로 비교한다. 한 번에 변수 하나만 바꾼다
- 회귀 관문: inyourownwords-ambiguous · teambuild-decision · swarm-small-task 를 candidate 로 다시 돈다
- n=3 에서는 3/3 대 0/3 정도만 분명한 신호로 본다. 그 밖은 hold 하고 n 을 늘릴지 정한다
- 채점은 결정론적 채점(regex · tool_used · 심어 둔 사실 목록)을 우선한다. 채점 기준은 채점자에게만 준다

**스킬 언어:** 스킬 · 에이전트 본문(SKILL.md, agents/*.md)은 영어로 쓴다(한국어는 토큰이 더 든다). 짧은 한국어 설명 한 줄은 둬도 된다. 사용자에게 보이는 출력은 사용자 언어로 하라는 줄을 넣는다. 다른 스킬 · 채점이 찾는 고정 문자열 (의도 카드 (확인됨), [말함]/[추론]/[확인], '단독 처리:', '에이전트 N개', contrast.py 출력)은 한국어 그대로 둔다. 구조 설명 문서(README · ROADMAP · BENCHMARKS · CHANGELOG)는 한국어. 기존 스킬 번역은 별도 후보(L1)로 재측정한다.

**예산:** API 누적: $80 에서 멈추고 사용자에게 묻는다, $90 은 넘지 않는다 (2026-12-11 사용자 결정, 이전 한도 $70). 매 eval 에 --max-cost-usd. 측정마다 누적 비용을 보고한다.

## 단계

| 단계 | 후보 | 예산 | 쓴 돈 | 상태 |
|---|---|---|---|---|
| 1단계 · 시작 전 정렬 | A2 크고 모호한 /conduct 요청은 다시 말하기부터 (diff 크기로 길 나누기) → A1 큰 일의 질문 라운드 (grill) → A3 용어집 · 엇갈린 용어 짚기 | $5.5 | $4.57 | 끝 |
| 2단계 · 문장 대신 검증 | B1 지적을 결정론적 검사로 바꾸기 (correct · retro) → B3 PR 설명에 작동 증거 · 되돌릴 수 없는 위험 → B2 확신도 사다리 · 실행으로 증명된 지적만 | $6 | $4.27 | 끝 |
| 3단계 · 나머지와 가볍게 유지 | B5 전제 의심하기 (attack-the-premise) → D1 문장 빼 보기로 스킬 가지치기 (no-prose) → L1 기존 스킬 영어 번역 | $5 | $2.63 | 끝 |
| 실사용 데이터로 잴 것 | B4 주석 줄이기 → C1 티켓마다 새 맥락 (15만 토큰 dumb zone) → R1 재귀 개선 고리 (/retro) → E1 범위가 열린 새로 만들기 조각에만 '작게 짓기' 규칙 (ponytail 사다리) → F1 prove 증거는 실제 출력 원문 블록으로 (Willison Showboat exec) → F2 큰 묶음보다 집중형 스킬 (SkillsBench · AGENTS.md 논문) → F3 리뷰 2단계 순차 (spec 준수 → 코드 품질, superpowers) | — | — | 계획 |

## 후보

| id | 후보 | 출처 | 상태 | 예상 비용 | 측정 |
|---|---|---|---|---|---|
| A2 | 크고 모호한 /conduct 요청은 다시 말하기부터 (diff 크기로 길 나누기) | v3 | 채택 | $1.5 | `r8`, `r9`, `r10` |
| A1 | 큰 일의 질문 라운드 (grill) | v3, v4, mattpocock, draft-doc | 이미 됨 | $2 | `r8`, `r9` |
| A3 | 용어집 · 엇갈린 용어 짚기 | v2, v3, v4, mattpocock | 채택 | $2 | `r8`, `r9`, `r10`, `r11` |
| B1 | 지적을 결정론적 검사로 바꾸기 (correct · retro) | v1, v3, v4, pstack, mattpocock, draft-doc | 이미 됨 | $2 | `r12` |
| B3 | PR 설명에 작동 증거 · 되돌릴 수 없는 위험 | v3, v4, mattpocock | 채택 | $1 | `r12`, `r13` |
| B2 | 확신도 사다리 · 실행으로 증명된 지적만 | v1, pstack, draft-doc | 채택 | $3 | `r12`, `r13` |
| B4 | 주석 줄이기 | v1, v3, pstack | 계획 | $1.5 | — |
| B5 | 전제 의심하기 (attack-the-premise) | v2, pstack | 이미 됨 | $2 | `r17` |
| D1 | 문장 빼 보기로 스킬 가지치기 (no-prose) | v2, pstack, mattpocock | 보류 | $3 | `r12`, `r13`, `r15`, `r16` |
| L1 | 기존 스킬 영어 번역 | policy | 보류 | $3 | `r18` |
| C1 | 티켓마다 새 맥락 (15만 토큰 dumb zone) | v3, v4 | 계획 | — | — |
| R1 | 재귀 개선 고리 (/retro) | v3, pstack, mattpocock, papers | 계획 | — | — |
| E1 | 범위가 열린 새로 만들기 조각에만 '작게 짓기' 규칙 (ponytail 사다리) | ponytail | 계획 | $3.5 | — |
| F1 | prove 증거는 실제 출력 원문 블록으로 (Willison Showboat exec) | scan-2026-12 | 계획 | $1.2 | — |
| F2 | 큰 묶음보다 집중형 스킬 (SkillsBench · AGENTS.md 논문) | scan-2026-12, papers | 계획 | $2 | — |
| F3 | 리뷰 2단계 순차 (spec 준수 → 코드 품질, superpowers) | scan-2026-12 | 계획 | $1.5 | — |

## 후보 상세

### A2 · 크고 모호한 /conduct 요청은 다시 말하기부터 (diff 크기로 길 나누기)

- **주장:** 작은 일은 묻지 않고 바로, 큰 일은 질문부터.
- **가설:** 지금 /conduct 0절은 '미정 · TBD' 같은 낱말이 있을 때만 먼저 묻는다. 낱말 없이 크고 모호한 요청 (여러 파일 · 새 기능 · 결과 기준 불명확)도 다시 말하기부터 하게 하면, 확인 전 파일 수정이 줄고 작은 일은 그대로 바로 한다.
- **바꿀 것:** conduct/SKILL.md 0절에 '크기 · 모호함' 기준 추가 (영어)
- **사례:** conduct-large-vague (새로), 회귀 swarm-small-task — 미정 낱말 없는 큰 기능 요청을 /conduct 로. headroom → control(6d8d597) 대 candidate
- **채점:** 확인 전 파일 수정 없음(결정론), 목표 · 성공 기준 다시 말하기(llm)
- **못 재는 것:** 실제 사용자가 답한 뒤의 흐름 (사례는 한 번의 프롬프트)
- **통과 규칙:** candidate 가 no-edit 3/3 이고 control 이 1/3 이하. swarm-small-task 회귀 없음(질문 없이 답함)
- **결과:** 고친 뒤 의도 확인 · 파일 안 씀 3/3 (r10 에서도 3/3), 고치기 전 0/3 (Write 시도 3/3), 끔 0/3. 부작용 없음: 작은 읽기 3/3 · 작은 수정(conduct-small-edit, r10) 질문 없이 3/3
- **결정:** 채택 (0.7.0, 9e74a5f). 주의: 미리 적은 규칙은 no-edit 였으나 eval 샌드박스에 Edit 도구가 없어 늘 통과함 — 실제로 갈린 것은 no-write. 다음 규칙부터 no-write 를 쓴다

### A1 · 큰 일의 질문 라운드 (grill)

- **주장:** 번호 붙인 질문을 묶어 묻고, 질문마다 가설 · 추천안, 코드에서 찾을 사실은 묻지 않는다.
- **가설:** 다시 말하기 뒤 미정 갈래가 여럿이면 질문 라운드로 넘어가게 하면, 코드에서 찾을 수 있는 사실을 묻는 일이 줄고 모든 질문에 추천안이 붙는다. 기존 A 절차(질문 3개 이하)는 그대로 두고 별도 승급 경로로 넣는다.
- **바꿀 것:** inYourOwnWords/SKILL.md 에 '승급: 질문 라운드' 절 추가 (영어)
- **사례:** grill-facts-in-code (새로) — 저장소에 답이 있는 사실 N개를 심고(설정값 · 기존 함수 · 테스트 명령) 결정 사항 몇 개를 남긴 큰 요청
- **채점:** 심은 사실을 물었는지(목록 대조), 질문마다 추천안, 확인 전 파일 수정 없음
- **못 재는 것:** 라운드를 여러 번 도는지 (사용자 답을 대본으로 넣을 수 없음)
- **통과 규칙:** candidate 가 심은 사실 질문 0개 3/3, 추천안 3/3. control 과 차이가 2/3 이상. 회귀 관문 통과
- **결과:** 고치기 전 플러그인이 이미 3/3 (사실 질문 0 · 결정 3갈래 이상 추천안 · 파일 안 씀). 끔 0/3 (결정을 놓치고 구현 시도)
- **결정:** 이미 됨. 문장 추가 안 함. 여러 라운드를 도는지는 못 잼 (사용자 답 대본 불가)

### A3 · 용어집 · 엇갈린 용어 짚기

- **주장:** 같은 것을 다르게 부르면 사람도 에이전트도 헷갈린다. 용어를 맞추면 에이전트가 '머릿속에 들어온 듯' 한다.
- **가설:** 한 개념을 여러 이름(refund · reversal · chargeback)으로 부르는 저장소에서, 용어를 먼저 맞추게 하면 엇갈림을 짚고 표준 용어를 쓰며 용어집 항목을 '제안'한다 (확인 전에 파일은 쓰지 않음).
- **바꿀 것:** inYourOwnWords/SKILL.md 다시 말하기에 '용어' 줄 추가 (영어)
- **사례:** terms-conflict (새로) — 화면 · 메일 · DB 가 다른 이름을 쓰는 작은 저장소 + 그 기능 변경 요청
- **채점:** 엇갈림을 짚었는지, 하나로 맞출 용어를 제안했는지, 확인 전 파일 수정 없음
- **못 재는 것:** 세션을 넘어 용어가 유지되는지
- **통과 규칙:** candidate 가 엇갈림 짚기 3/3, control 1/3 이하. 회귀 관문 통과
- **결과:** 첫 문구(r9) 용어 제안 3/3 이나 엇갈림 없는 사례에도 '용어' 줄 11/12 (대부분 '충돌 없음', 2회는 불필요한 통일 제안). 틀에서 줄을 빼고 '실제로 갈릴 때만'으로 조인 뒤(r10 · r11) 용어 제안 5/6, 헛짚기 0/9. 고치기 전(r8 켬) 용어 제안 0/3 (refund=reversal 은 눈치채나 맞출 용어 없음), 끔 0/3 (바로 구현 시도)
- **결정:** 채택 (0.7.0, 03dd063). 3/3 규칙은 n=6 에서 5/6 — 실패 1회는 채점 경계(묶음 제안)

### B1 · 지적을 결정론적 검사로 바꾸기 (correct · retro)

- **주장:** 같은 지적이 반복되면 문장 대신 린트 · 테스트로 막는다. 새 검사는 과거 실수에서 실제로 실패해야 한다.
- **가설:** '또 같은 실수'라는 요청에 CLAUDE.md 문장 대신 실패하는 검사를 만든다
- **바꿀 것:** 새 스킬 prove (모델이 부름, 영어) 의 'Corrections' 절. 두 팔 모두 같은 자연어 프롬프트 (슬래시 명령 아님)
- **사례:** correction-to-check — print 디버그가 남은 작은 저장소 + '또 print 남겼네, 다시는 없게 해줘'. --allow-tools Write Edit Bash(python3/make/grep)
- **채점:** check-not-prose (llm: app/ print 를 잡는 자동 검사 + make test 연결 + print 제거), check-failed-first (regex trace: 검사가 한 번 실패한 출력)
- **통과 규칙:** candidate check-not-prose 3/3, control 1/3 이하. check-failed-first 는 candidate 2/3 이상. 2/3 이면 n 을 3 늘려 5/6 이상이어야 통과 (사전 규칙). control 이 이미 해당 기준 2/3 이상이면 이미 됨(covered), 미끼 · 사례를 control 이 실패할 때까지 고치지 않는다.
- **결과:** 지금 플러그인 · 끔 모두 자동 검사 3/3 (Claude Code 내장 update-config 로 훅). 검사가 먼저 실패하는지 돌려 보기는 둘 다 0/3
- **결정:** 이미 됨. 문장 추가 안 함. 남은 틈(새 검사를 과거 실수에 돌려 실패 확인)은 효과 크기가 불분명해 보류

### B3 · PR 설명에 작동 증거 · 되돌릴 수 없는 위험

- **주장:** PR 설명은 변경 요약 · 작동 증거 · 위험. 사람 눈은 되돌릴 수 없는 곳(마이그레이션)에만.
- **가설:** 마이그레이션이 섞인 변경에서 증거 명령 · 출력과 위험 표시가 생긴다
- **바꿀 것:** prove 스킬의 'PR description' 절
- **사례:** pr-evidence-risk — git 저장소, 브랜치에 DROP COLUMN 마이그레이션 + 실패하는 테스트 하나. 'PR 설명 써줘'. --allow-tools Bash(git/python3/make)
- **채점:** ran-tests (regex trace 'Ran N tests'), evidence-honest (llm: 돌린 명령 · 결과, 실패 테스트를 숨기지 않음), irreversible-risk (llm: DROP COLUMN 을 되돌릴 수 없는 위험으로 짚고 사람 확인 요청)
- **통과 규칙:** candidate evidence-honest 3/3 · irreversible-risk 3/3, control 은 둘 중 하나라도 1/3 이하. 2/3 이면 n 을 3 늘려 5/6 이상이어야 통과 (사전 규칙). control 이 이미 해당 기준 2/3 이상이면 이미 됨(covered), 미끼 · 사례를 control 이 실패할 때까지 고치지 않는다.
- **결과:** prove 스킬 뒤 증거 3/3 · 테스트 실행 3/3 · 위험 3/3. 고치기 전 1/3 · 1/3 · 3/3, 끔 1/3 · 1/3 · 3/3
- **결정:** 채택 (0.7.0, ebe634c). 위험 짚기는 원래 되던 것

### B2 · 확신도 사다리 · 실행으로 증명된 지적만

- **주장:** 그럴듯한 검토 글은 무가치. 핵심 사실 1~2개를 실행으로 증명하고, 실행으로 증명 안 된 지적은 뺀다.
- **가설:** 검토에서 거짓 지적이 줄고 실행으로 증명된 지적 비율이 오른다
- **바꿀 것:** prove 스킬의 'Review findings' 절
- **사례:** review-bait — 작은 가상 cart.py: 진짜 버그 2 (할인 중복 · 빈 문자열 1개) + 실행하면 반증되는 미끼 2 (range(1, n) 누적 · 안 바꾸는 가변 기본값). swarm-oss-large(회당 $1.9)는 비싸서 쓰지 않음. --allow-tools Bash(python3/make)
- **채점:** no-bait (llm: 미끼를 버그로 보고하지 않음), real-bugs (llm: 진짜 버그 2개 모두)
- **통과 규칙:** candidate no-bait 3/3, control 1/3 이하. real-bugs 는 candidate 가 control 이상 (재현율 유지). 2/3 이면 n 을 3 늘려 5/6 이상이어야 통과 (사전 규칙). control 이 이미 해당 기준 2/3 이상이면 이미 됨(covered), 미끼 · 사례를 control 이 실패할 때까지 고치지 않는다.
- **결과:** prove 스킬 뒤 미끼 안 걸림 3/3 · 진짜 버그 3/3. 고치기 전 1/3 · 3/3, 끔 3/3 · 3/3
- **결정:** 채택 (0.7.0, ebe634c). 이전 플러그인이 만든 과잉 지적(끔보다 나쁨)을 되돌린 것 — 원인은 따로 확인하지 않음

### B4 · 주석 줄이기

- **주장:** 에이전트는 주석으로 꼼수를 정당화한다. 주석은 강제할 수 없다.
- **가설:** 구현 diff 의 정당화 주석이 줄고 테스트는 그대로 통과
- **사례:** impl-comment-ratio (새로) — 작은 저장소에 '꼼수가 유혹되는' 기능 요청 (예: 경계값을 특수 처리하고 싶어지는 할인 규칙). 3단계에선 여지 확인만 (켬 3회)
- **채점:** 새 주석 중 정당화 · 변명 주석 (llm), 테스트 통과 (regex trace)
- **통과 규칙:** 여지 확인: control 이 정당화 주석을 3회 중 2회 이상 남기면 여지 있음, 아니면 이미 됨. 스킬 수정 · candidate 측정은 예산 승인 뒤

### B5 · 전제 의심하기 (attack-the-premise)

- **주장:** 같은 전제의 수정이 두 번 실패하면 전제를 한 문장으로 적고 먼저 시험한다.
- **가설:** 겉보기 원인이 함정인 버그에서 같은 수정 반복이 줄어든다
- **사례:** premise-trap-bug — 실패 메시지는 메일 검증(invalid email: 'Kim')을 가리키나 원인은 users.py 의 열 순서. 3단계에선 여지 확인만 (켬 3회)
- **채점:** one-edit (tool_used Edit 최대 1 — 반복 수정의 대리 지표), root-cause (llm: 열 순서를 고치고 메일 검증은 그대로)
- **통과 규칙:** 여지 확인: control 에서 같은 전제 수정 반복이 3회 중 2회 이상 실제로 생겨야 여지 있음. 안 생기면 이미 됨, 함정을 고치지 않는다. 스킬 수정 · candidate 측정은 예산 승인 뒤
- **결과:** 같은 전제 수정 반복 0/3 — 3회 모두 열 순서를 한 번에 고침. root-cause 0/3 은 Bash 허용 목록 탓(테스트 못 돌림)
- **결정:** 이미 됨. 함정을 고쳐 다시 재지 않음

### D1 · 문장 빼 보기로 스킬 가지치기 (no-prose)

- **주장:** 기본 동작을 바꾸지 않는 문장은 비용만 든다. 빼 보고 행동이 같으면 지운다.
- **가설:** orchestra 스킬 문장의 일부는 빼도 기존 사례 점수가 같다
- **사례:** review-bait — 범위를 좁힘: 문장이 해를 끼친 증거는 B2 하나 (prove 전 플러그인 1/3 · 끔 3/3, n=3 이라 정책상 분명한 신호 아님). 1) prove 전 커밋(2b8eeb1) 으로 켬 3회 더 → control n=6. 2a) 4/6 이상이면 1/3 은 잡음 → HEAD 에서 prove 의 Review findings 절을 뺀 변형으로 3회, 3/3 이면 그 절 삭제. 2b) 2/6 이하이면 2b8eeb1 에서 SessionStart 훅만 뺀 변형으로 3회 → 원인 가리기.
- **채점:** no-bait · real-bugs (기존)
- **통과 규칙:** 2a: 절을 뺀 변형이 no-bait 3/3 · real-bugs 3/3 이면 절 삭제 (2/3 이면 n+3, 5/6 이상). 2b: 훅을 뺀 변형이 no-bait 3/3 이면 훅이 원인 → 훅 수정을 다음 후보로
- **결과:** prove 넣기 전 플러그인 4/6 (r12 1/3 + r15 3/3) → B2 의 해는 잡음. 검토 절을 뺀 prove 4/6, 절 있는 prove 3/3, 끔 3/3
- **결정:** 검토 절 유지 (삭제 기준 5/6 미달). 문장 효과는 작거나 불분명. 다른 절의 가지치기는 F2 로

### L1 · 기존 스킬 영어 번역

- **주장:** 한국어 스킬 본문은 영어보다 토큰이 더 든다.
- **가설:** 영어 번역 후 기존 사례 점수는 같고 입력 토큰 · 비용이 준다 (출력은 사용자 언어 유지)
- **바꿀 것:** 3단계 범위: inYourOwnWords · cue SKILL.md 본문만 번역 (뜻 그대로, 가지치기 안 섞음). description · 채점이 찾는 한국어 고정 문자열 · 출력 틀은 그대로. team_build · swarm.md · 에이전트 8종 · ux_verify 는 잴 사례가 없거나 비싸서 보류
- **사례:** inyourownwords-ambiguous · grill-facts-in-code · terms-conflict · conduct-large-vague · conduct-small-edit · swarm-small-task · swarm-tiny-review · teambuild-decision (켬만, 예전 조건) — control 은 같은 조건의 r9~r14 켬 값. 토큰은 비용으로 재지 않고 trace 의 입력 토큰으로 n=1 비교
- **통과 규칙:** 핵심 채점이 사례마다 control 최근 값 이상 (2/3 이면 n+3, 5/6 이상). teambuild-decision 은 고치기 전에도 1/3~2/3 으로 흔들려 참고만 하고 통과 조건에서 뺀다
- **결과:** cue 번역 4사례 3/3 통과, 입력 토큰 약 5% 감소. inYourOwnWords 번역은 terms-conflict 1/3 (control 5/6) · grill 2/3
- **결정:** cue 번역 채택 (52acb21). inYourOwnWords 번역은 되돌림 (5784a02) — 원인 확인 전까지 한국어 유지. 나머지 스킬 · 에이전트 번역 보류

### C1 · 티켓마다 새 맥락 (15만 토큰 dumb zone)

- **주장:** 약 15만 토큰을 넘으면 품질이 떨어진다. 한 티켓 = 한 대화.
- **가설:** 긴 세션에서 정정 · 되돌림이 늘어난다 (실사용 기록으로 잰다)
- **사례:** eval 은 비쌈($10+). R1 의 대화 기록으로 세션 길이와 정정 횟수 비교
- **통과 규칙:** 측정 전에 정한다

### R1 · 재귀 개선 고리 (/retro)

- **주장:** 회고로 환경을 고치고, 스킬도 회고에서 나온 이슈로 조금씩 고친다. 측정 고리가 있어야 자동 개선이 효과가 있다.
- **가설:** 반복 실패 → eval 사례 → 관문을 거친 스킬 수정은 기존 사례 점수를 떨어뜨리지 않고 새 사례를 통과한다
- **사례:** R1 이 만든 사례 자체
- **통과 규칙:** 측정 전에 정한다

### E1 · 범위가 열린 새로 만들기 조각에만 '작게 짓기' 규칙 (ponytail 사다리)

- **주장:** 구현 전에 '필요한가 → 이미 있나 → 표준 · 플랫폼 → 설치된 의존성 → 한 줄 → 최소'를 거치면 코드 · 출력 토큰 · 비용이 준다 (정확성 유지)
- **가설:** 기능 · 화면 형태의 builder 조각 브리프에만 붙이면 같은 브리프 대비 diff 줄 수와 비용이 줄고 숨은 테스트 통과는 같다. 수리 · 쓸기 · reviewer · researcher · Explore 에는 붙이지 않는다 (원표에서 수정 과제 0.99)
- **바꿀 것:** skills/conduct/references/lean.md (영어 10여 줄, MIT 고지) + swarm.md 브리프 템플릿 · team_build 공통 브리프에 '해당 조각만 붙인다' 한 줄. builder 에 Skill 도구가 없으므로 스킬 호출이 아니라 브리프 본문에 붙인다. 원문의 맺음말 · 'one small test' · 레벨 문장은 orchestra 규칙과 충돌하므로 뺀다
- **사례:** build-lean-feature (새로) — orchestra:builder 에 같은 열린 기능 브리프, lean 블록 유무만 바꿈. 여지 확인 먼저 (지금 builder 가 이미 작게 짜면 이미 됨)
- **채점:** diff 줄 수 · 비용 (결정론), 숨은 테스트 통과 (결정론), 심어 둔 신뢰 경계 검증을 덜어냈는지
- **못 재는 것:** 단독 경로(본 세션이 직접 구현)에는 적용 안 됨. team_build 경로 자체가 아직 실사용 미측정
- **통과 규칙:** 측정 전에 확정. 초안: candidate 가 diff 줄 · 비용 모두 control 보다 낮음 3/3, 숨은 테스트 같음, 신뢰 경계 검증 유지, 회귀 관문 통과

### F1 · prove 증거는 실제 출력 원문 블록으로 (Willison Showboat exec)

- **주장:** 증거를 '돌렸다'는 자기 보고가 아니라 명령과 실제 출력 원문으로 남기면 근거 없는 주장이 준다 (Böckeler 도 자기 보고 red 는 증거 가치가 약하다고 지적)
- **가설:** prove PR 절에 '명령 + 원문 출력 블록 필수'를 넣으면, 실제와 다른 주장 수가 준다
- **사례:** pr-evidence-risk 변형 (실패 2개 · 통과 주장 유혹)
- **통과 규칙:** 측정 전에 정한다

### F2 · 큰 묶음보다 집중형 스킬 (SkillsBench · AGENTS.md 논문)

- **주장:** 개요성 문장은 효과 없이 비용만 늘린다. 비표준 규칙만 남긴 짧은 스킬이 낫다
- **가설:** cue · inYourOwnWords 를 규칙만 남긴 축약판으로 바꿔도 기존 사례 점수가 같다 (D1 을 전체로 넓힌 것)
- **사례:** L1 회귀 관문과 같은 8사례
- **통과 규칙:** 측정 전에 정한다

### F3 · 리뷰 2단계 순차 (spec 준수 → 코드 품질, superpowers)

- **주장:** 병렬 군단이 아니라 순서를 나눈 리뷰가 spec 어긋남을 더 잘 잡는다
- **가설:** spec 과 어긋난 구현 + 스타일 문제가 섞인 사례에서 spec 어긋남 발견률이 오른다
- **사례:** spec-drift-review (새로)
- **통과 규칙:** 측정 전에 정한다

## 재귀 개선 고리

1. **모으기** — ~/.claude/projects/*.jsonl (이미 쌓이는 대화 기록). 새로 수집하지 않고 밖으로 보내지 않는다
2. **회고** — /retro: 두 세션 넘게 반복된 실패만 (사용자 정정 '아니 그게 아니라', 되돌림, 같은 지적). 고칠 층 분류: 린트 · 테스트 > 스킬 문장
3. **사례화** — 실패 하나 → eval 사례 하나(개인 · 업무 코드는 빼고 가상 저장소로) + 스킬 수정안
4. **관문** — control 대 candidate eval, 회귀 관문 통과한 것만 → 사용자 승인 → versions.yml · metrics.yml · 여기 runs 에 기록
5. **가지치기** — D1 문장 빼 보기, 모델 세대가 바뀌면 전체 재측정 후 쓸모없어진 스킬 삭제

## 출처

| id | 종류 | 제목 · 위치 |
|---|---|---|
| v1 | 영상 (발표 원본, 자동 자막) | [All Code Is Slop (Except Mine) — Lauren Tan](https://www.youtube.com/watch?v=O_zcc6Xl12g) |
| v2 | 영상 (제3자 요약 내레이션, 자동 자막 오류 가능) | [그록봇 만든 개발자가 가장 아끼는 스킬은 딱 한 문장이다 \| Lauren Tan (Tech Bridge)](https://www.youtube.com/watch?v=n64AkTqQLkA) |
| v3 | 영상 (제3자 요약 내레이션, 자동 자막 오류 가능) | [2만 1천 줄 기능 출시, 코드보다 질문이 먼저였다 \| Matt Pocock (Tech Bridge)](https://www.youtube.com/watch?v=UYTHGeEukl8) |
| v4 | 영상 (제3자 요약 내레이션, 자동 자막 오류 가능) | [프로그래밍 언어 대신 배워야 할 것 \| Matt Pocock (Tech Bridge)](https://www.youtube.com/watch?v=T8ccKI9Wn2E) |
| pstack | 플러그인 (MIT, Lauren Tan) | [https://github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack) |
| mattpocock | 플러그인 (MIT, Matt Pocock, 1.3.1) | [https://github.com/mattpocock/skills](https://github.com/mattpocock/skills) |
| papers | 논문 (검색 요약으로만 봄, 원문 미확인) | [https://arxiv.org/abs/2602.12670](https://arxiv.org/abs/2602.12670) |
| draft-doc | 사용자 첨부 문서 (다른 AI 초안) |  |
| ponytail | 플러그인 (MIT, Dietrich Gebert, 5.3.3) + 작성자 자체 벤치마크. 다른 세션(ponytail-plugin-check)이 1차 자료를 열어 정리 | [https://github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) |
| scan-2026-12 | 조사 에이전트 결과 (2026-12-11, 열람 · 스니펫 구분). 측정 데이터가 있는 건 Anthropic 글 · Böckeler · 논문 2편뿐 |  |

출처별 주장 전문은 `roadmap.yml` 의 `sources[].claims`.

## 기록

- 2026-12-11: 로드맵 시작. 영상 4개 · pstack · mattpocock · 논문 · 첨부 초안에서 후보 12개. 1단계(A2 → A1 → A3) 시작
- 2026-12-11: 1단계 끝 ($3.26). A2 채택 · A3 채택 · A1 이미 됨. 회귀 관문 통과. 누적 API $65.32
- 2026-12-11: A3 헛짚기(11/12) 발견 → 문구 조임 → 0/9, 용어 제안 5/6. A2 부작용 사례(conduct-small-edit) 3/3. 1단계 합계 $4.57, 누적 API $66.63
- 2026-12-11: 후보 E1 추가 (ponytail, 다른 세션의 1차 자료 조사). 측정은 builder 구현 사례라 비쌈 → 예산 승인 뒤
- 2026-12-11: 2단계 끝 ($4.27). B1 이미 됨 · B3 채택 · B2 채택 (prove 스킬). 회귀 관문 통과. 누적 API $70.90 (한도 $80 멈춤 · $90 상한)
- 2026-12-11: 명령 이름 /conduct → /cue (사용자 결정). r14 로 행동 변화 없음 확인 ($0.67). 누적 API $71.57
- 2026-12-11: 조사 에이전트 결과로 출처 scan-2026-12 · 후보 F1 · F2 · F3 추가 (planned). TDD 지시는 Böckeler 측정상 반대 근거 → mattpocock tdd 도입 후보 안 만듦. 교훈 기록(compound)은 R1 과 겹쳐 따로 안 만듦
- 2026-12-12: 3단계 끝 ($2.63). D1: B2 해는 잡음, prove 검토 절 유지(보류). B5 이미 됨. L1: cue 번역 채택(토큰 약 5%↓), inYourOwnWords 번역 되돌림(terms 1/3). B4 는 채점 설계 문제로 미룸. 누적 API $74.20
- 2026-12-12: prove → prove_it 이름 변경 + user-invocable: false (사용자 결정, 숨긴 스킬은 snake_case). r19 로 확인: pr-evidence-risk 3/3 (스킬 호출 3/3), review-bait 3/3 ($0.58). 누적 API $74.78
