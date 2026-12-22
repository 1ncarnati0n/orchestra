<!-- 생성 파일: 직접 고치지 마세요. 원본 versions.yml → python3 scripts/render_docs.py -->

# 변경 기록

버전마다 바꾼 것과 그 버전에서 잰 성능을 함께 적습니다. 성능 숫자의 자세한 표는 [`orchestra/evals/BENCHMARKS.md`](orchestra/evals/BENCHMARKS.md)에 있습니다.

| 버전 | 날짜 | 상태 | 한 줄 |
|---|---|---|---|
| [0.7.1](#071--2026-12-23-릴리스됨) | 2026-12-23 | 릴리스됨 | Opus 5.6에 맞춰 opus 기본 effort를 high에서 medium으로 내리고, 서로 부딪치던 지시 네 군데를 하나로 맞췄습니다 |
| [0.7.0](#070--2026-12-13-릴리스됨) | 2026-12-13 | 릴리스됨 | 외부 주장(영상 4개 · pstack · mattpocock · 논문)을 후보로 두고 eval로 하나씩 검증해 채택하는 로드맵을 시작했습니다 |
| [0.6.0](#060--2026-12-11-릴리스됨) | 2026-12-11 | 릴리스됨 | 이름을 theSwarm → orchestra, /weAreTheSwarm → /conduct로 바꿨습니다 |
| [0.5.0](#050--2026-12-11-릴리스-전) | 2026-12-11 | **릴리스 전** | eval을 만들어 돌린 결과를 바탕으로 비용 관문 · 등급 규칙 · UX 스킬을 고쳤습니다 |
| [0.4.0](#040--2026-12-11-릴리스됨) | 2026-12-11 | 릴리스됨 | UX 검증 스킬과 UX 전문 에이전트를 더했습니다 |
| [0.3.1](#031--2026-12-11-릴리스됨) | 2026-12-11 | 릴리스됨 | 이름 규칙을 정했습니다 |
| [0.3.0](#030--2026-12-11-릴리스됨) | 2026-12-11 | 릴리스됨 | 모델 선택 · 팀 구성 스킬을 고치고 슬래시 메뉴에서 숨겼습니다 |
| [0.2.0](#020--2026-12-11-릴리스됨) | 2026-12-11 | 릴리스됨 | orchestra를 theSwarm으로 바꾸고 명령어 3종을 더했습니다 |
| [0.1.0](#010--2026-12-10-릴리스-전) | 2026-12-10 | **릴리스 전** | incarnation-plugins 마켓플레이스의 orchestra 플러그인으로 시작했습니다 |

## 0.7.1 — 2026-12-23 (릴리스됨)

Opus 5.6에 맞춰 opus 기본 effort를 high에서 medium으로 내리고, 서로 부딪치던 지시 네 군데를 하나로 맞췄습니다. mattpocock 플러그인 없이도 쓸 수 있게 가르치기(/teachMe) · 깊게 묻기 명령을 더했고, 지난 대화에서 되풀이된 문제를 찾는 /retro를 넣었습니다. 효과가 확인되지 않은 UX 기능은 줄였습니다. 이번 버전부터 측정은 API 키 없이 Claude Code 세션에서 직접 비교합니다.

### 추가
- /teachMe: 짧은 질문에는 바로 답하고, 원하면 연습 문제와 복습 기록으로 이어 가르침 (로드맵 T1)
- /inYourOwnWords deep: 계획에서 정하지 않은 것을 차례로 남김없이 물음 (로드맵 T1)
- /retro: 지난 대화에서 여러 세션에 걸쳐 되풀이된 문제를 찾아 가장 작은 고침을 제안, 고른 것만 적용. Claude Code 전용 (로드맵 R1)

### 변경
- pick_model · builder-deep: opus 기본 effort high → medium. 원인 모를 버그 추적은 high, 되돌리기 어려운 변경 실행은 xhigh 그대로 (로드맵 M1)
- pick_model: 판단이 서지 않으면 effort는 기본값에서 시작하고, 추론 부족으로 실패했을 때 올림
- 띄우기 전 다시 말하기 조건: 'opus · high 이상' → 'opus로 구현하는 조각' (inYourOwnWords · team_build · cue)
- toMeMyAgents: effort는 바꾸거나 실행하는 위험 역할만 올림. logic-reviewer는 도메인 해석이 깊을 때 opus · medium으로 올림 (로드맵 M2)
- han_gul: 이오덕의 『우리글 바로쓰기』 · 『우리 문장 쓰기』를 조사해 군더더기 규칙을 넓히고, 한글로만 쓰면 뜻이 갈리는 말(3연패 · 심심한 사과)과 읽는 사람 검사를 추가. 지금 사전에 있는 말은 틀렸다고 하지 않음 (로드맵 H2)
- /inYourOwnWords 용어 맞추기: 정한 말로 기존 화면 · 메일 글도 함께 바꾸는 것을 계획에 넣음 (로드맵 A3)

### 제거
- ux-researcher 에이전트. UX 조사는 researcher가 맡음 (로드맵 U1)
- ux_verify의 근거 목록 · 전체 검토 절차 · 대비 계산 스크립트. 시험 계획 규칙만 남김 (로드맵 U1)
- pick_model: 두 번 실패하면 원인과 상관없이 등급을 올리는 규칙 (추론 부족일 때만 올림)
- cue 군단 절차의 조사 research · 경험 ux 형태 (읽기 전용 일에는 군단 절차를 쓰지 않음)

### 측정 · 채점
- 사례 builder-deep-impl (숨긴 테스트 15개) · han-gul-direct (켬 · 끔 직접 비교) 추가
- BENCHMARKS 2절 판정표를 넣음 · 폐기 · 넣지 않음 · 보류로 나눔
- 2026-12-22부터 API 키 없이 본 세션에서 직접 비교 (사용자 결정)

### 성능
- M1 opus medium 대 high: 숨긴 테스트 모두 15/15, 직접 비교(각 2회) 환산 비용 약 12% · 시간 약 29% 감소
- M2 회귀 확인: 정한 세 사례와 inyourownwords 3/3. teambuild-decision 판정은 고치기 전 · 뒤 모두 0/3
- H1 /han_gul: 맞춤법 · 옳은 표현 · 함정 · 문체는 켬 · 끔 모두 만점, 군더더기 표현 줄이기만 32/32 대 16/32
- H2 han_gul 보완: 새 문장 고침 9/30 → 29/30, 고치면 안 되는 문장 30/30 유지 (sonnet, 각 2회)
- T1 /teachMe 실제 대화: 켬 14/14 대 끔 6/14, mattpocock 5/14 (sonnet, 각 2회)
- T1 deep: 결정 11.0개 대 끔 10.3개, grilling 10.5개. N3 /handoff: 차이가 없어 넣지 않음
- A3 용어 맞추기: 구현 뒤 화면 · 메일이 한 말로 맞음 2/4 → 4/4, 용어 문단 없음 0/4 (sonnet)
- U1 줄인 UX 판: 시험 계획 6/6 · 나머지 45/45로 줄이기 전과 같음, 비용 43% 감소 (sonnet, 사례 4개 각 3회)
- R1 /retro: 되풀이된 문제 8개 중 평균 7.0개 대 그냥 부탁 4.7개 (opus, 2회 대 3회)
- C1 긴 세션: 바로잡기 비율 15만 토큰 미만 13.7% 대 이상 18.2%, 문턱이 보이지 않아 규칙을 넣지 않음
- M3 Opus 5.6: 작은 수정 바로 처리 3/3, 큰 요청 먼저 확인 3/3
- 측정 기록: `r20`, `r21`, `r22`, `r23`, `r24`, `r25`, `r26`, `r27`, `r28`, `r29`, `r30`, `r31`, `r32`, `r33`, `r34`, `r35`, `r36`, `r37`, `r38`, `r39`, `r40`, `r41`, `r42`, `r43`, `r44`, `r45`, `r46`, `r47`, `r48` (BENCHMARKS.md 측정 기록 절)

<sub>커밋: 9c9cf6d · cf28ed8 · 1319345</sub>

## 0.7.0 — 2026-12-13 (릴리스됨)

외부 주장(영상 4개 · pstack · mattpocock · 논문)을 후보로 두고 eval로 하나씩 검증해 채택하는 로드맵을 시작했습니다. 1 · 2단계에서 후보 6개를 측정해 4개를 채택했고(A2 · A3 · B3 · B2), 2개는 이미 되어 있었습니다(A1 · B1). 명령 이름은 /inYourOwnWords · /cue로 바꿨습니다. Codex에서도 같은 절차를 쓸 수 있게 했고, 한국어 교정 스킬 /han_gul을 더했습니다.

### 호환성 깨짐
- 명령 /inYourOwnWord → /inYourOwnWords (스킬 orchestra:inYourOwnWords). 영어 관용구 · 원본 pstack /in-your-own-words에 맞춤
- 명령 /conduct → /cue (지휘자가 들어올 때를 알리는 신호). 0.7.0 미릴리스라 옛 이름 별칭 없음. eval 사례 폴더 conduct-* 와 지난 기록은 그대로 둠

### 추가
- Codex 지원: orchestra/.codex-plugin · codex-skills(cue · in-your-own-words · to-me-my-agents · han-gul)는 공통 절차(orchestra/skills)를 읽는 얇은 연결 파일, 적용 규칙은 orchestra/CODEX.md. 설치 검사 scripts/check_codex.py. Codex는 세션 시작 훅을 실행하지 않음
- 로드맵 1단계 A2: /cue(옛 /conduct) 0절 — '미정' 낱말이 없어도 크고 모호한 요청(새 기능 · 여러 파일, 범위 · 성공 기준 없음)은 의도를 먼저 확인하고, 작은 일은 바로 처리
- 로드맵 1단계 A3: /inYourOwnWords — 한 개념의 다른 이름(화면 · 코드 · 메시지)을 짚고 맞출 용어를 제안 (확인 전 파일 안 씀)
- 검증 로드맵: roadmap.yml → ROADMAP.md (외부 주장 → 가설 → eval → 채택/기각)
- 스킬 본문 영어 원칙 (새로 쓰는 문장부터, 기존 번역은 L1으로 따로 측정). cue 본문은 영어로 옮김 (L1)
- 로드맵 2단계: prove_it 스킬 (모델만 부름, 슬래시 메뉴에 안 나옴) — PR 설명에는 돌린 증거와 되돌릴 수 없는 위험을 쓰게 하고(B3), 버그 검토는 실행으로 증명한 지적만 인정(B2)
- /han_gul 스킬: 한국어 문체 바꾸기(이다체 ↔ 합니다체 · 해요체) · 교정(A 고침 · B 교정 · C 제안만) · 이오덕식 다듬기. 『이오덕의 글쓰기』 인용은 허락받아 실음(MIT 범위 밖). 측정 전 도입, 측정은 로드맵 H1

### 변경
- README · ROADMAP · CHANGELOG · BENCHMARKS를 합니다체로 교정 · 교열 (원본 YAML과 render_docs.py 고정 문장 포함)
- 파일 형식 정책: 기본값 없이 데이터 효율로 고름 (roadmap.yml policy.format)
- eval 사례 inyourownword-ambiguous → inyourownwords-ambiguous (지난 측정 기록도 새 이름으로 묶음)
- 검토자 등급을 하나로: logic-reviewer 기본 opus · high → sonnet · medium (도메인 판단이 깊으면 opus · medium). 읽기 전용 검수자에게는 xhigh를 쓰지 않고, '만든 에이전트보다 낮은 등급 금지' 규칙은 삭제 (pick_model · team_build · README)
- builder · builder-deep: 브리프가 준 worktree · 작업 브랜치에서만 커밋. 없으면 커밋하지 않고 바꾼 파일 목록만 보고

### 수정
- inYourOwnWords 제목 'In Your Own Word' → 'In Your Own Words'
- ux_verify evidence.md가 없는 'SKILL.md 3절 · 6절'을 가리키던 것 → full-review.md 3절 · 6절
- contrast.py: --alpha를 앞에 쓰면 죽던 것, --alpha 범위 (0~1) · 값 빠짐 · hex 아닌 글자 검사 (argparse)
- 조사: /conduct으로 · /conduct이 · /conduct과 → 로 · 가 · 와

### 측정 · 채점
- 사례 7개 추가: conduct-large-vague(A2) · conduct-small-edit(A2 부작용) · grill-facts-in-code(A1) · terms-conflict(A3) · correction-to-check(B1) · pr-evidence-risk(B3) · review-bait(B2)

### 성능
- A2 크고 모호한 요청: 고친 뒤 의도 확인 3/3 (고치기 전 0/3, 끔 0/3)
- A3 엇갈린 용어: 맞출 용어 제안 5/6 (고치기 전 0/3, 끔 0/3), 엇갈림 없는 사례 헛짚기 0/9
- A2 부작용 없음: 작은 수정(conduct-small-edit) 질문 없이 3/3
- B3 PR 설명: 돌린 증거 · 실패 보고 3/3 (고치기 전 1/3)
- B2 검토 미끼: 안 걸림 3/3, 고치기 전 플러그인 4/6, 절을 뺀 변형 4/6, 끔 3/3 — 효과 작거나 불분명, 절 유지
- L1 cue 본문 영어: 4사례 3/3, 첫 요청 입력 토큰 약 5% 감소. inYourOwnWords 번역은 terms-conflict 1/3로 되돌림
- B5 전제 의심: 이미 됨 (같은 전제 반복 0/3)
- B1 지적을 검사로: 이미 됨 (켬 · 끔 3/3)
- /cue 이름 변경 뒤 행동 같음: 작은 일 · 짧은 검토 · 작은 수정 · 큰 요청 4사례 핵심 채점 3/3 (r14)
- A1 질문 라운드: 고치기 전에도 3/3 → 이미 됨, 문장 안 넣음
- 회귀 관문 통과 (inyourownwords · swarm-small-task · grill 3/3, teambuild 판정 2/3 ≥ r7 1/3)
- 측정 기록: `r8`, `r9`, `r10`, `r11`, `r12`, `r13`, `r14`, `r15`, `r16`, `r17`, `r18`, `r19` (BENCHMARKS.md 측정 기록 절)

<sub>커밋: 9396eee</sub>

## 0.6.0 — 2026-12-11 (릴리스됨)

이름을 theSwarm → orchestra, /weAreTheSwarm → /conduct로 바꿨습니다. eval에서 에이전트 군단 자체는 단독 · 기본 편성보다 결과가 낫지 않았고, 효과는 지휘(의도 확인 · 등급 명시 · 맞춤 구성 · 불필요한 군단 막기)에서 나왔습니다.

### 호환성 깨짐
- 설치 이름이 orchestra@orchestra로 바뀜. 기존 theSwarm은 지우고 다시 설치
- 명령 /weAreTheSwarm → /conduct, 에이전트 · 스킬 접두어 theSwarm: → orchestra:

### 추가
- /conduct 0절: 요청 · 명세에 '미정' · 정할 것이 있으면 단독 일이어도 먼저 묻고, 확인 전에는 파일을 고치지 않음
- 에이전트를 띄울 때 한 줄 알림 (에이전트 수 · 영역 · model · effort · 이유)
- 문서 체계: 원본 YAML(versions.yml, orchestra/evals/metrics.yml) → scripts/render_docs.py → CHANGELOG.md · BENCHMARKS.md

### 변경
- /conduct: 읽기 · 검토 · 조사는 군단 절차를 쓰지 않음. 1만 줄 초과는 영역만 나누고 검토자 등급은 sonnet · medium
- pick_model: 읽기 전용 보안 · 금액 검토 sonnet · high → sonnet · medium
- ux_verify: contrast.py를 스킬 Base directory 절대경로로, cd · 변수 · 반복문 없이 부르도록 명시
- README · 설명을 '지휘' 중심으로

### 제거
- 편성표 규칙("편성표 없이 Agent 호출 금지")과 편성표 형식 — 준수 0/3
- evals/RESULTS.md · REPORT.md — 내용은 metrics.yml로 옮김 (원문은 git 기록 3be96fb에 있음)

### 측정 · 채점
- contrast-script-ran 지표: 대비 스크립트가 실제로 돌았는지
- inyourownword 채점 문구: 측정 가능한 성공 기준 · 추천안 표현 범위를 명확히 (재측정 안 함)

### 성능
- 미정 사항 사례: 켬 질문 3/3 · 파일 수정 0/3 (끔 바로 구현 3/3)
- werkzeug 21,000줄: 켬 $2.91 · 240초 → $1.90 · 149초 (끔 $1.91 · 140초), 버그 12/15 대 11/15
- 측정 기록: `r7` (BENCHMARKS.md 측정 기록 절)

<sub>커밋: c4da5ed · 3be96fb · e7e32bd</sub>

## 0.5.0 — 2026-12-11 (릴리스 전)

> 버전 번호만 올렸고 태그 · 릴리스는 하지 않았습니다. 0.6.0 릴리스에 포함됩니다.

eval을 만들어 돌린 결과를 바탕으로 비용 관문 · 등급 규칙 · UX 스킬을 고쳤습니다.

### 추가
- eval 사례 13개 (evals/), 실제 오픈소스 사례 2개 (requests 5,600줄, werkzeug 21,000줄)
- weAreTheSwarm 비용 관문: 작은 일은 /weAreTheSwarm으로 불려도 단독, 이유를 한 줄로 알림
- ux_verify 빠른 경로와 '빠뜨리지 않는 세 가지' (직접 계산 · 출처 직접 열기 · 시험 계획)

### 변경
- weAreTheSwarm 본문을 나눔 (7.8KB → 4.0KB, 군단 절차는 references/swarm.md)
- pick_model: effort는 바꾸거나 실행하는 일이 되돌리기 어려울 때만 올림. 읽기 전용 검토는 기본값
- weAreTheSwarm: 읽기 · 검토만 하는 일이고 약 1만 줄 · 30파일 이하면 단독
- ux_verify 본문 축소 (6.6KB → 2.5KB), 전체 절차는 references/full-review.md
- ux-researcher 기본 effort high → medium
- inYourOwnWord를 다른 스킬이 열 수 있게 disable-model-invocation 제거

### 측정 · 채점
- 플러그인 고유 형식(출처 표시 · 편성 글자 · 에이전트 수) grader를 점수에서 빼고 지표로 옮김
- swarm-formation → swarm-tiny-review (단독이 정답)

### 성능
- 짧은 검토: 군단 $0.77 → 단독 $0.07, 같은 결과
- 3,300줄 검토: 켬 $0.12 / 끔 $0.24 (sonnet), $0.26 / $0.61 (opus), 같은 결과
- requests 5,600줄: 켬 평균 $1.45 · 174초 → $0.46 · 84초 (끔 $0.48 · 101초), 버그 4/4
- 측정 기록: `r2`, `r3-smoke`, `r3`, `r4-opus`, `r4`, `r5`, `r6` (BENCHMARKS.md 측정 기록 절)

<sub>커밋: 6e544f1 · c723ee9 · f2d7686 · bc22b67 · bd1eeea · 8b72284 · 2f8b17b · 3d6de40</sub>

## 0.4.0 — 2026-12-11 (릴리스됨)

UX 검증 스킬과 UX 전문 에이전트를 더했습니다.

### 추가
- ux_verify 스킬: 근거 세기(규범 · 강함 · 보통 · 약함/통념 · 관행) · 맥락 옮김 · 판정 · 시험 계획, references/evidence.md, scripts/contrast.py (WCAG 대비)
- ux-researcher 에이전트 (sonnet · high)

### 변경
- ui-reviewer가 ux_verify를 쓰도록

### 성능
- 의도 확인 1.00 대 0.12, pick_model 1.00 대 0.25, toMeMyAgents 1.00 대 0.33 (sonnet, 2회)
- UX: 기준선 0.92~1.00, 비용 약 1.6배
- 측정 기록: `r1`, `r1-haiku` (BENCHMARKS.md 측정 기록 절)

<sub>커밋: ac511f8</sub>

## 0.3.1 — 2026-12-11 (릴리스됨)

이름 규칙을 정했습니다. 사용자가 부르는 명령은 camelCase, 숨긴 스킬은 snake_case로 씁니다.

### 변경
- pick-model → pick_model, team-build → team_build

<sub>커밋: 7728ab9</sub>

## 0.3.0 — 2026-12-11 (릴리스됨)

모델 선택 · 팀 구성 스킬을 고치고 슬래시 메뉴에서 숨겼습니다.

### 변경
- pick-model: 띄울지 판단 · 세 축 · 표 · 애매한 경우 · 실패 원인별 조치
- team-build: 의도 카드 · 검토 팀 · 결정 문서 · 물결별 worktree · 재검수 · 눈으로 확인 관문
- 두 스킬 user-invocable: false

<sub>커밋: 062e97a</sub>

## 0.2.0 — 2026-12-11 (릴리스됨)

orchestra를 theSwarm으로 바꾸고 명령어 3종을 더했습니다.

### 추가
- /weAreTheSwarm (편성 · 실행), /toMeMyAgents (프로젝트 맞춤 에이전트 구성), /inYourOwnWord (의도 확인, Lauren Tan pstack /in-your-own-words 바탕, MIT)
- MIT 라이선스

### 변경
- 플러그인 · 마켓플레이스 이름 theSwarm

<sub>커밋: bd50b9c · 1ace7fc</sub>

## 0.1.0 — 2026-12-10 (릴리스 전)

incarnation-plugins 마켓플레이스의 orchestra 플러그인으로 시작했습니다.

### 추가
- 에이전트 7종: Explore, mechanic, researcher, builder, builder-deep, logic-reviewer, ui-reviewer
- 스킬 pick-model, team-build, SessionStart 훅 (model · effort 명시 규칙)

<sub>커밋: 3d42c39 · 69049b3 · 257cc29 · 69dd94f</sub>

