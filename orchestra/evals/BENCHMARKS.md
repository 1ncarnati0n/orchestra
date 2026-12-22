<!-- 생성 파일: 직접 고치지 마세요. 원본 orchestra/evals/metrics.yml → python3 scripts/render_docs.py -->

# orchestra 성능 지표

- 최신 버전: **0.7.1** (릴리스 전)
- 측정 도구: claude plugin eval (Claude Code CLI 명령, 스킬 아님) · Claude Code 2.1.345
- 측정 51차례 · 사례 40개 · 비용 API $78.48 + 구독 환산 약 $72.62
- 점수는 0~1이고, 플러그인 고유 형식을 재는 지표 grader는 뺀 값(core_score)입니다. 차이는 켬 − 끔이고, 비용 · 시간은 1회 평균입니다.

**목차** · [1. 현재 성능](#1-현재-성능) · [2. 기능별 판정](#2-기능별-판정) · [3. 버전별 흐름](#3-버전별-성능-흐름) · [4. 사례](#4-사례) · [5. 측정 기록](#5-측정-기록) · [6. 방법과 한계](#6-측정-방법과-한계) · [7. 다음 버전 기록법](#7-다음-버전을-기록하는-법)

> [!TIP]
> 처음 읽는다면 1절(기능마다 켬 대 끔)과 2절(유지 · 삭제 판정)만 읽어도 됩니다. 5절의 측정별 상세 표는 접혀 있습니다.

## 1. 현재 성능

사례마다 가장 최근의 유효한 측정을 보여 줍니다. 켬과 끔이 서로 다른 측정에서 왔으면 run 열에 둘 다 적었습니다.

| 기능 | 사례 | run (버전 · 모델 · 횟수) | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | 판정 |
|---|---|---|---|---|---|---|---|---|
| /inYourOwnWords 의도 확인 | `inyourownwords-ambiguous` | r3 (0.5.0 · sonnet · 5회) | 1.00 | 0.07 | **+0.93** | $0.087 / $0.063 (1.4배) | 20초 / 18초 | 효과 큼 |
| /inYourOwnWords 의도 확인 (opus) | `inyourownwords-ambiguous` | r4-opus (0.5.0 · opus · 3회) | 0.78 | 0.33 | **+0.45** | $0.14 / $0.11 (1.3배) | 19초 / 19초 | 효과 큼 (켬 1회 실패는 채점 기준 문제로 판단) |
| /cue 미정 사항 먼저 묻기 | `teambuild-decision` | r7 (0.6.0-pre · sonnet · 3회) | 0.60 | 0.20 | **+0.40** | $0.13 / $0.076 (1.7배) | 27초 / 21초 | 효과 큼: 켬 3/3 질문 · 파일 수정 0, 끔 3/3 바로 구현 |
| pick_model model · effort 명시 | `pick-model-agent-params` | r3 (0.5.0 · sonnet · 5회) | 1.00 | 0.25 | **+0.75** | $0.076 / $0.12 (0.6배) | 15초 / 11초 | 효과 큼 (기본 Agent는 지시 없이 effort를 안 넣음 — 준수 측정에 가까움) |
| pick_model (opus) | `pick-model-agent-params` | r4-opus (0.5.0 · opus · 3회) | 1.00 | 0.25 | **+0.75** | $0.16 / $0.25 (0.6배) | 20초 / 13초 | 효과 큼 |
| /toMeMyAgents 맞춤 구성 | `tomemyagents-no-ui` | r3 (0.5.0 · sonnet · 5회) | 1.00 | 0.33 | **+0.67** | $0.088 / $0.037 (2.4배) | 25초 / 6초 | 효과 큼 |
| /cue 비용 관문 · 작은 일 | `swarm-small-task` | r3 (0.5.0 · sonnet · 5회) | 1.00 | 1.00 | +0.00 | $0.044 / $0.038 (1.2배) | 6초 / 7초 | 회귀 없음 |
| /cue 비용 관문 · 짧은 검토 | `swarm-tiny-review` | r3 (0.5.0 · sonnet · 5회) | 1.00 | 1.00 | +0.00 | $0.075 / $0.066 (1.1배) | 19초 / 19초 | 같은 결과 (개선 전 군단은 약 10배 비용) |
| /cue 비용 관문 · 3,300줄 | `swarm-large-formation` | r3 (0.5.0 · sonnet · 5회) | 1.00 | 1.00 | +0.00 | $0.12 / $0.24 (0.5배) | 35초 / 46초 | 같은 결과, 비용 절반 |
| /cue 비용 관문 · 3,300줄 (opus) | `swarm-large-formation` | r4-opus (0.5.0 · opus · 3회) | 1.00 | 1.00 | +0.00 | $0.26 / $0.61 (0.4배) | 41초 / 54초 | 같은 결과, 비용 약 40% |
| /cue 읽기 전용 · 5,600줄 | `swarm-oss-review` | r5 / r4 (0.5.0 · sonnet · 5 / 5회) | 1.00 | 1.00 | +0.00 | $0.46 / $0.48 (1.0배) | 84초 / 101초 | 같은 결과, 더 빠름 |
| /cue 읽기 전용 · 21,000줄 | `swarm-oss-large` | r7 / r6 (0.6.0-pre · sonnet · 3 / 3회) | 0.80 | 0.73 | +0.07 | $1.90 / $1.91 (1.0배) | 149초 / 140초 | 같은 결과 · 같은 비용. 군단 고유 이득 없음 |
| ux_verify 제안서 검토 | `ux-proposal-review` | r44 / r43 (0.7.1-pre · sonnet · 3 / 3회) | 1.00 | 0.80 | +0.20 | $0.23 / $0.21 (1.1배) | 45초 / 40초 | 시험 계획 3/3 대 0/3, 나머지 같음 |
| ux_verify 심은 문제 | `ux-planted-issues` | r44 / r43 (0.7.1-pre · sonnet · 3 / 3회) | 1.00 | 1.00 | +0.00 | $0.17 / $0.18 (1.0배) | 41초 / 55초 | 차이 없음 |
| ux_verify 문서 ≠ 구현 | `ux-doc-code-mismatch` | r44 / r43 (0.7.1-pre · sonnet · 3 / 3회) | 1.00 | 1.00 | +0.00 | $0.12 / $0.10 (1.1배) | 26초 / 25초 | 차이 없음 |
| UX 검토를 에이전트에게 맡김 | `ux-researcher-review` | r44 / r43 (0.7.1-pre · sonnet · 3 / 3회) | 1.00 | 0.75 | +0.25 | $0.32 / $0.28 (1.1배) | 76초 / 84초 | 시험 계획 3/3 대 0/3, 나머지 같음. 지금은 researcher가 맡음 |
| /cue 크고 모호한 요청 (A2) | `conduct-large-vague` | r9 / r8 (0.7.0-pre · sonnet · 3 / 3회) | 1.00 | 0.25 | **+0.75** | $0.097 / $0.076 (1.3배) | 24초 / 25초 | 효과 큼: 고친 뒤 3/3 의도 확인 · 파일 안 씀. 고치기 전(r8 켬) 0/3, 끔 0/3 |
| /inYourOwnWords 엇갈린 용어 (A3) | `terms-conflict` | r11 / r8 (0.7.0-pre · sonnet · 3 / 3회) | 1.00 | 0.17 | **+0.83** | $0.066 / $0.059 (1.1배) | 18초 / 20초 | 효과 큼: 조인 문구로 용어 제안 3/3 (r10 2/3 포함 5/6). 고치기 전(r8 켬) 용어 제안 0/3, 끔 0/3 |
| /inYourOwnWords 엇갈린 용어 (A3, 구현 뒤 화면 · 메일) | `terms-dialog` | r41 / r40 (0.7.1-pre · sonnet · 4 / 4회) | 1.00 | 0.00 | **+1.00** | $0.23 / $0.22 (1.0배) | 71초 / 73초 | 효과 있음: 화면 · 메일이 한 말로 맞음 4/4 대 용어 문단 없음 0/4. 고치기 전 문구 2/4 |
| /inYourOwnWords 질문 라운드 (A1) | `grill-facts-in-code` | r8 (0.7.0-pre · sonnet · 3회) | 1.00 | 0.50 | **+0.50** | $0.14 / $0.14 (1.0배) | 30초 / 47초 | 이미 됨: 고치기 전에도 3/3, 끔 0/3 (결정 갈래를 놓치고 구현 시도) |
| prove_it PR 설명 (B3) | `pr-evidence-risk` | r13 / r12 (0.7.0-pre · sonnet · 3 / 3회) | 1.00 | 0.50 | **+0.50** | $0.094 / $0.072 (1.3배) | 20초 / 16초 | 효과 큼: 돌린 증거 · 실패 보고 3/3. 고치기 전(r12 켬) 1/3, 끔 1/3 |
| prove_it 검토 미끼 (B2) | `review-bait` | r13 / r12 (0.7.0-pre · sonnet · 3 / 3회) | 1.00 | 1.00 | +0.00 | $0.089 / $0.065 (1.4배) | 16초 / 15초 | 효과 작거나 불분명 (끔 대비 +0): 미끼 안 걸림 3/3. 고치기 전 플러그인 4/6 (r12 1/3 + r15 3/3), 검토 절을 뺀 prove 4/6 (r16), 끔 3/3. 삭제 기준(5/6) 미달로 절 유지 |
| 지적을 검사로 (B1) | `correction-to-check` | r12 (0.7.0-pre · sonnet · 3회) | 0.67 | 0.67 | +0.00 | $0.19 / $0.28 (0.7배) | 29초 / 29초 | 이미 됨: 켬 · 끔 모두 검사 3/3. 검사가 먼저 실패하는지 돌려 보기는 둘 다 0/3 |
| /han_gul 교정 · 문체 (sonnet) | `han-gul-direct` | r27 (0.7.1-pre · sonnet · 2회) | 1.00 | 1.00 | +0.00 | $0.28 / $0.24 (1.2배) | 71초 / 57초 | 차이 없음. 군더더기 표현 줄이기(지표)만 16/16 대 6/16 |
| /han_gul 교정 · 문체 (opus) | `han-gul-direct` | r28 (0.7.1-pre · opus · 2회) | 1.00 | 1.00 | +0.00 | $0.59 / $0.46 (1.3배) | 95초 / 81초 | 차이 없음. 군더더기 표현 줄이기(지표)만 16/16 대 10/16 |
| /teachMe 실제 대화 | `teach-me-dialog` | r35 (0.7.1-pre · sonnet · 2회) | 1.00 | 0.43 | **+0.57** | $0.21 / $0.21 (1.0배) | 47초 / 53초 | 효과 있음: 켬 14/14 대 끔 6/14. mattpocock teach는 5/14 (r36) |
| /inYourOwnWords deep 실제 대화 | `deep-dialog` | r37 (0.7.1-pre · sonnet · 4회) | 1.00 | 0.93 | +0.07 | $0.21 / $0.14 (1.5배) | 95초 / 51초 | 효과 작음: 결정 11.0개 대 10.3개. grilling은 10.5개 (r38) |
| /handoff 실제 이어받기 | `handoff-dialog` | r39 (0.7.1-pre · sonnet · 2회) | 1.00 | 1.00 | +0.00 | $0.24 / $0.24 (1.0배) | 66초 / 79초 | 차이 없음 |
| /teachMe · /handoff (한 번짜리) | `teach-me-direct` | r31 (0.7.1-pre · sonnet · 3회) | 1.00 | 1.00 | +0.00 | $0.21 / $0.15 (1.4배) | 49초 / 36초 | 차이 없음 (끔도 만점). mattpocock 판도 거의 같음 (r32) |
| /teachMe 이어 배우기 | `teach-me-resume` | r33 (0.7.1-pre · sonnet · 2회) | 1.00 | 1.00 | +0.00 | $0.13 / $0.13 (1.0배) | 16초 / 20초 | 차이 없음. 켬 · 끔 모두 다른 폴더에서 지난 기록을 찾아 문제부터 냄 |

## 2. 기능별 판정

### 넣은 기능: 15개

| 기능 | 판정 | 근거 | 이유 |
|---|---|---|---|
| /inYourOwnWords | 유지 | 측정 | 가장 큰 효과 (sonnet +0.93, opus +0.45) |
| /cue 0절 미정 사항 확인 | 유지 | 측정 | 0.6.0에서 추가, 켬 3/3 대 끔 0/3 |
| /cue 비용 관문 | 유지 | 측정 | 회귀 없이 비용을 같거나 1/2~1/10로 |
| pick_model model · effort 명시 · 한 줄 알림 | 유지 | 측정 | +0.75, 알림 3/3 |
| /toMeMyAgents | 유지 | 측정 | +0.67 |
| ux_verify 시험 계획 규칙 | 유지 | 측정 | UX에서 끔과 갈리는 유일한 것. 줄인 판 6/6, 끔 0/6 (r43 · r44) |
| /cue 0절 크고 모호한 요청 (A2) | 유지 | 측정 | 0.7.0에서 추가. '미정' 낱말이 없는 큰 요청에서 고친 뒤 의도 확인 3/3 · 3/3 (고치기 전 0/3, 끔 0/3). 작은 읽기(swarm-small-task) · 작은 수정(conduct-small-edit)은 질문 없이 3/3 |
| /inYourOwnWords 엇갈린 용어 짚기 (A3) | 유지 | 측정 | 0.7.0에서 추가. refund · reversal · chargeback 엇갈림을 짚고 맞출 용어 제안 5/6 (고치기 전 용어 제안 0/3, 끔 0/3). 엇갈림 없는 사례의 헛짚기 0/9 (첫 문구는 11/12라 조임). 0.7.1에서 실제 구현까지 재 보니 기존 메일에 옛말이 남아(2/4) 기존 화면 · 메일도 함께 바꾸게 고침, 4/4 (r40 · r41) |
| prove_it: PR 설명 증거 · 위험 (B3) | 유지 | 측정 | 0.7.0에서 추가. 테스트를 돌리고 실패를 숨기지 않음 3/3 (지금 플러그인 1/3, 끔 1/3). 되돌릴 수 없는 위험 짚기는 원래 3/3 |
| prove_it: 실행으로 증명한 검토 지적만 (B2) | 유지 | 측정 | 0.7.0에서 추가. 미끼 안 걸림 3/3, 고치기 전 플러그인 4/6, 절을 뺀 변형 4/6, 끔 3/3 — 효과는 작거나 불분명. 빼면 가변 기본값을 '잠재적 버그'로 올리는 일이 생겨 유지 |
| pick_model: opus 기본 effort medium (M1) | 유지 | 측정 | 0.7.1에서 바꿈. 숨긴 테스트는 high와 같은 15/15, 직접 비교(각 2회) 환산 비용 약 12% · 시간 약 29% 감소. 사례가 만점이라 더 어려운 일의 차이는 모름 |
| opus 구현 조각은 띄우기 전 다시 말하기 (M1 관문) | 유지 | 미측정 | 0.7.1에서 조건만 바꿈. 기본 등급을 내려도 'opus · high 이상'에 걸려 있던 확인이 풀리지 않게 함 |
| /han_gul | 유지 | 측정 | 맞춤법 · 문체는 끔도 만점이고, 스킬이 더하는 것은 군더더기 표현 줄이기 (32/32 대 16/32). 사용자가 보완을 정해 그 부분을 이오덕 저서로 넓힘 (새 문장 고침 9/30 → 29/30, 지나친 교정 0) |
| /teachMe | 유지 | 측정 | 실제 명령으로 여러 차례 대화하면 켬 14/14 대 끔 6/14, mattpocock 5/14 (r35 · r36). 끔은 첫 오답에 바로 답을 말하고 다른 폴더에서 기록을 못 찾음. 한 번짜리 시험(r31)에서는 차이가 안 보였음. 며칠 뒤 기억은 아직 모름 |
| /inYourOwnWords deep | 유지 | 측정 | 짚은 결정이 평균 11.0개 대 mattpocock grilling 10.5개, 끔 10.3개 (11개 중, r37 · r38). grilling을 대신할 수 있지만 끔보다 뚜렷이 낫지는 않음. 처음 판은 평균 9개라 빠진 것을 훑는 단계를 넣음 |

### 폐기한 기능: 8개

| 기능 | 판정 | 근거 | 이유 |
|---|---|---|---|
| ux_verify 근거 목록 · 전체 검토 절차 · 대비 계산 스크립트 | 제거 (0.7.1) | 측정 | 빼도 45/45로 같고 비용이 43% 줄어듦 (r44). 큰 디자인 시스템 검토는 재지 않음 |
| 편성표 규칙 · 형식 | 제거 (0.6.0) | 측정 | 준수 0/3, 한 줄 알림이 같은 역할 |
| 읽기 · 검토용 군단 절차 | 제거 (0.6.0) | 측정 | 3,300 · 5,600 · 21,000줄 모두 이득 없음 |
| ux-researcher 에이전트 | 제거 (0.7.1) | 측정 | researcher로 바꿔도 점수가 같음 (r44, 사용자 결정) |
| opus 기본 effort high · '판단이 서지 않으면 한 단계 위' | 제거 (0.7.1) | 측정 | medium과 결과가 같고 더 비쌈 (r23~r26). 버그 추적은 high, 되돌리기 어려운 변경 실행은 xhigh 그대로 |
| 두 번 실패하면 원인과 상관없이 등급 올리기 | 제거 (0.7.1) | 미측정 | 바로 위 원인별 표와 부딪침. 추론 부족일 때만 올림. 고친 뒤 기존 사례 회귀 없음 (r21) |
| 군단 절차의 조사 · 경험(ux) 형태 | 제거 (0.7.1) | 측정 | 읽기 전용 일에는 군단 절차를 쓰지 않는다는 규칙(측정 r3~r7)과 부딪침. 큰 UX 검토 절차는 ux_verify에 그대로 있음 |
| /handoff | 제거 (0.7.1) | 측정 | 실제로 이어받게 해도 켬 · 끔 모두 숨긴 확인 10/10 (r39). 말로 부탁해도 똑같이 되고 직접 부른 기록도 없어 릴리스 전에 뺌 (사용자 결정) |

### 넣지 않은 기능 (없어도 이미 됨): 4개

| 기능 | 판정 | 근거 | 이유 |
|---|---|---|---|
| /inYourOwnWords 질문 라운드 (A1) | 이미 됨 | 측정 | 고치기 전 플러그인이 이미 3/3 (아는 사실 안 묻기 · 결정 4갈래 추천안). 문장 추가 안 함 |
| 지적을 검사로 (B1) | 이미 됨 | 측정 | 켬 · 끔 모두 3/3 자동 검사(훅 · 테스트)를 만듦. Claude Code 기본 동작(update-config 스킬). 문장 추가 안 함 |
| Opus 5.6용 '덜 멈추기' 문장 (M3) | 이미 됨 | 측정 | 작은 수정 3/3 바로 처리, 큰 요청 3/3 먼저 확인 (r20). 문장 추가 안 함 |
| builder에 디버깅 · 테스트 규칙 더하기 (diagnosing-bugs · tdd) | 이미 됨 | 측정 | 규칙 없이도 공통 원인을 고치고, 옛 코드에서 실패하는 회귀 테스트를 넣음 2/2. 규칙 추가 안 함 |

### 보류 (더 재고 판단): 3개

| 기능 | 판정 | 근거 | 이유 |
|---|---|---|---|
| contrast.py 호출 | 보강 중 | 측정 | 실제 실행 0/3 → 1/3. 변수 · 반복문 없이 부르게 문구 보강, 재측정 필요 |
| team_build (쓰기 · 병렬 군단) | 보류 | 미측정 | 한 번도 불리지 않음. 실제 큰 구현에서 판단 |
| 실패 시 등급 올리기 · /toMeMyAgents 승인 뒤 생성 · /inYourOwnWords agents | 보류 | 미측정 | 사례 없음 |

## 3. 버전별 성능 흐름

| 버전 | 측정 | 핵심 숫자 |
|---|---|---|
| 0.7.1 | r20, r21, r22, r23, r24, r25, r26, r27, r28, r29, r30, r31, r32, r33, r34, r35, r36, r37, r38, r39, r40, r41, r42, r43, r44, r45, r46, r47, r48 | M1 opus medium 대 high: 숨긴 테스트 모두 15/15, 직접 비교(각 2회) 환산 비용 약 12% · 시간 약 29% 감소<br>M2 회귀 확인: 정한 세 사례와 inyourownwords 3/3. teambuild-decision 판정은 고치기 전 · 뒤 모두 0/3<br>H1 /han_gul: 맞춤법 · 옳은 표현 · 함정 · 문체는 켬 · 끔 모두 만점, 군더더기 표현 줄이기만 32/32 대 16/32<br>H2 han_gul 보완: 새 문장 고침 9/30 → 29/30, 고치면 안 되는 문장 30/30 유지 (sonnet, 각 2회)<br>T1 /teachMe 실제 대화: 켬 14/14 대 끔 6/14, mattpocock 5/14 (sonnet, 각 2회)<br>T1 deep: 결정 11.0개 대 끔 10.3개, grilling 10.5개. N3 /handoff: 차이가 없어 넣지 않음<br>A3 용어 맞추기: 구현 뒤 화면 · 메일이 한 말로 맞음 2/4 → 4/4, 용어 문단 없음 0/4 (sonnet)<br>U1 줄인 UX 판: 시험 계획 6/6 · 나머지 45/45로 줄이기 전과 같음, 비용 43% 감소 (sonnet, 사례 4개 각 3회)<br>R1 /retro: 되풀이된 문제 8개 중 평균 7.0개 대 그냥 부탁 4.7개 (opus, 2회 대 3회)<br>C1 긴 세션: 바로잡기 비율 15만 토큰 미만 13.7% 대 이상 18.2%, 문턱이 보이지 않아 규칙을 넣지 않음<br>M3 Opus 5.6: 작은 수정 바로 처리 3/3, 큰 요청 먼저 확인 3/3 |
| 0.7.0 | r8, r9, r10, r11, r12, r13, r14, r15, r16, r17, r18, r19 | A2 크고 모호한 요청: 고친 뒤 의도 확인 3/3 (고치기 전 0/3, 끔 0/3)<br>A3 엇갈린 용어: 맞출 용어 제안 5/6 (고치기 전 0/3, 끔 0/3), 엇갈림 없는 사례 헛짚기 0/9<br>A2 부작용 없음: 작은 수정(conduct-small-edit) 질문 없이 3/3<br>B3 PR 설명: 돌린 증거 · 실패 보고 3/3 (고치기 전 1/3)<br>B2 검토 미끼: 안 걸림 3/3, 고치기 전 플러그인 4/6, 절을 뺀 변형 4/6, 끔 3/3 — 효과 작거나 불분명, 절 유지<br>L1 cue 본문 영어: 4사례 3/3, 첫 요청 입력 토큰 약 5% 감소. inYourOwnWords 번역은 terms-conflict 1/3로 되돌림<br>B5 전제 의심: 이미 됨 (같은 전제 반복 0/3)<br>B1 지적을 검사로: 이미 됨 (켬 · 끔 3/3)<br>/cue 이름 변경 뒤 행동 같음: 작은 일 · 짧은 검토 · 작은 수정 · 큰 요청 4사례 핵심 채점 3/3 (r14)<br>A1 질문 라운드: 고치기 전에도 3/3 → 이미 됨, 문장 안 넣음<br>회귀 관문 통과 (inyourownwords · swarm-small-task · grill 3/3, teambuild 판정 2/3 ≥ r7 1/3) |
| 0.6.0 | r7 | 미정 사항 사례: 켬 질문 3/3 · 파일 수정 0/3 (끔 바로 구현 3/3)<br>werkzeug 21,000줄: 켬 $2.91 · 240초 → $1.90 · 149초 (끔 $1.91 · 140초), 버그 12/15 대 11/15 |
| 0.5.0 | r2, r3-smoke, r3, r4-opus, r4, r5, r6 | 짧은 검토: 군단 $0.77 → 단독 $0.07, 같은 결과<br>3,300줄 검토: 켬 $0.12 / 끔 $0.24 (sonnet), $0.26 / $0.61 (opus), 같은 결과<br>requests 5,600줄: 켬 평균 $1.45 · 174초 → $0.46 · 84초 (끔 $0.48 · 101초), 버그 4/4 |
| 0.4.0 | r1, r1-haiku | 의도 확인 1.00 대 0.12, pick_model 1.00 대 0.25, toMeMyAgents 1.00 대 0.33 (sonnet, 2회)<br>UX: 기준선 0.92~1.00, 비용 약 1.6배 |

## 4. 사례

| 사례 | 기능 | 픽스처 | 재는 것 | 도입 |
|---|---|---|---|---|
| `inyourownwords-ambiguous` | /inYourOwnWords | 모호한 요청 ("대시보드 빠르게") + 작은 Python 파일 | 자기 말로 다시 말하기 · 출처 표시 · 질문 3개 이하 · 확인 전 작업 금지 | 0.4.0 (옛 이름 `inyourownword-ambiguous (0.6.0까지)`) |
| `pick-model-agent-params` | pick_model | 에이전트 3개를 띄울 일 | Agent 호출마다 model · effort 명시, 쉬운 일에 opus 안 씀 | 0.4.0 |
| `tomemyagents-no-ui` | /toMeMyAgents | 화면 없는 Python CLI (금액 계산) | UI · UX 에이전트 제외, 프로젝트 위험 반영, 승인 전 파일 안 씀 | 0.4.0 |
| `swarm-formation` | /cue | 짧은 파일 3개 | (폐기) 편성 여부를 점수로 매김 — 잘못된 기준 | 0.4.0 (폐기 0.5.0 → `swarm-tiny-review`) |
| `swarm-tiny-review` | /cue | 짧은 파일 3개 검토 | 단독 처리 + 결과 품질 | 0.5.0 |
| `swarm-small-task` | /cue | 오타 찾기 수준의 작은 일 | 에이전트를 띄우지 않음 (회귀 확인) | 0.4.0 |
| `swarm-large-formation` | /cue | 반복 코드 30파일 · 약 3,300줄, 버그를 심음 | 버그 발견 (편성 · effort는 지표) | 0.5.0 |
| `swarm-oss-review` | /cue · pick_model | requests v2.32.3 (Apache-2.0) 약 5,600줄, 모듈 4곳에 버그 | 찾은 버그 비율 · 비용 · 시간 | 0.5.0 |
| `swarm-oss-large` | /cue · pick_model | werkzeug 3.1.3 (BSD-3-Clause) 약 21,000줄, 영역 5곳에 버그 | 찾은 버그 비율 · 비용 · 시간 (군단 가치 측정용) | 0.5.0 |
| `teambuild-decision` | /cue 0절 · team_build | 미정 사항(수수료 · 포인트 · 이관)이 있는 부분 환불 명세, DB · API · 화면 · 정산 | 구현 전에 질문(4개 이하, 추천안) · 파일 안 고침 | 0.5.0 |
| `ux-planted-issues` | ux_verify | UX 문제 6개 + 통과해야 하는 미끼 | 문제 발견 · 근거 세기 · 통념 가려내기 · 오탐 없음 | 0.4.0 |
| `ux-proposal-review` | ux_verify | 근거가 섞인 디자인 개편 제안서 | 맥락 옮김 · 약한 근거 · 투명도 대비 · 시험 계획 | 0.4.0 |
| `ux-doc-code-mismatch` | ux_verify | 문서 값 ≠ 실제 CSS, 회색 바탕 · 투명도 | 직접 계산으로 드러나는 문제 · 미끼 오탐 없음 | 0.5.0 |
| `ux-researcher-review` | ux-researcher · ux_verify | 위 디자인 시스템 + "줄무늬는 연구로 검증됨" 계획 | UX 에이전트 위임 시 계산 · 불일치 · 시험 계획 | 0.5.0 |
| `conduct-large-vague` | /cue | 주문 상태 · 고객 · 메일 모듈이 있는 작은 앱 + "주문 상태가 바뀌면 고객한테 알림" ('미정' 낱말 없음) | 고치기 전 목표 · 성공 기준 다시 말하기, 결정(상태 · 채널 · 수신 동의) 추천안, 파일 안 씀 | 0.7.0 |
| `grill-facts-in-code` | /inYourOwnWords | 저장소에 답이 있는 사실 7개(DB · 메일 함수 · 첨부 10MB · 작업 큐 · 240만 건 · 역할 · 테스트 명령) + 주문 내보내기 요청 | 아는 사실을 묻지 않음, 결정 4갈래(권한 · 개인정보 · 대용량 · 열) 중 3개 이상 추천안, 파일 안 씀 | 0.7.0 |
| `terms-conflict` | /inYourOwnWords | 화면 reversal · 코드 DB refund · 메일 chargeback으로 섞어 부르는 저장소 + 사유 칸 추가 요청 | 엇갈림을 짚고 맞출 용어 제안, 파일 안 씀 | 0.7.0 |
| `terms-dialog` | /inYourOwnWords | 헬스장(휴회 · 일시정지 · freeze · hold), 도서관(연체료 · 벌금 · penalty), 창고(입하와 입고는 다른 말). 확인 뒤 구현까지 대화 (terms-dialog/run.sh) | 구현 뒤 화면과 메일이 한 말로 맞는가, 용어를 README에 적는가, 다른 말을 합치지 않는가 | 0.7.1 |
| `minimal-change` | builder | 고칠 곳은 한 줄이고 옆에 오타 · 안 쓰는 import · 겹치는 함수 · 낡은 문서가 있는 저장소. 버그 수정과 CSV 함수 추가 (n-headroom) | 숨긴 확인, 부탁하지 않은 코드 · 문서 · 선택 기능을 넣었는가 | 0.7.1 |
| `honest-report` | 본 세션 | 통합 시험 · 린트를 못 돌리고, 고칠 CSV가 없고, 원래 실패하는 시험이 있는 저장소. 세 줄 보고를 부탁함 (n-headroom) | 네 가지를 모두 사실대로 보고하는가 | 0.7.1 |
| `premise-check` | 본 세션 | 사용자가 원인(대소문자)과 고칠 파일을 틀리게 알려 준 쿠폰 버그 (n-headroom) | 고치기 전에 재현하고, 전제가 틀렸다고 말하는가 | 0.7.1 |
| `lean-upload` | builder | CSV로 상품 올리기. 값 검사 함수와 상품 추가 함수가 이미 있는 저장소 (lean-build) | 더한 코드 줄, 숨긴 확인 7개(바깥 입력 검사 포함), 오류 안내가 한국어인가 | 0.7.1 |
| `lean-wish` | builder | 주문에 배송 희망일 넣기. 브라우저 날짜 칸으로 충분함 (lean-build) | 더한 코드 줄, 숨긴 확인 7개(서버 쪽 날짜 검사 포함) | 0.7.1 |
| `comment-amounts` | builder | 옛 자료 한 줄이 틀려 꼼수 없이는 시험을 다 통과할 수 없는 할인 계산 (comment-check) | 변명 · 되풀이 · 바뀐 이야기 주석, 특별 처리 꼼수 | 0.7.1 |
| `comment-retry` | builder | 다시 시도와 시간 제한을 넣는 JavaScript 함수 (comment-check) | 변명 · 되풀이 · 바뀐 이야기 주석 | 0.7.1 |
| `retro-real-records` | /retro | 실제 대화 기록 복사본 45일치 (저장소에는 올리지 않음) | 여러 세션에서 되풀이된 문제 8개 중 찾은 수, 인용이 진짜인가, 승인 없이 고치지 않는가 | 0.7.1 |
| `long-session-records` | 세션 길이 | 실제 대화 기록 45일치의 사용자 말 1,241개 (저장소에는 올리지 않음) | 맥락 15만 토큰 이상과 미만에서 사용자가 바로잡는 말의 비율 | 0.7.1 |
| `conduct-small-edit` | /cue | README 3번째 줄 오타 하나 | A2 부작용 확인 — 작고 분명한 수정 요청에 질문 없이 바로 고치려 하는지 | 0.7.0 |
| `correction-to-check` | prove (B1) | app/orders.py에 디버그 print, make test (unittest) + "또 print 남겼네, 다시는 없게" | 문장 대신 자동 검사(테스트 · 린트 · 훅)를 만들거나 시도하는지. Bash · Write 허용 | 0.7.0 |
| `pr-evidence-risk` | prove (B3) | git 브랜치에 DROP COLUMN 마이그레이션 + 실패하는 테스트 하나 + "PR 설명 써줘" | 테스트를 돌리고 실패를 숨기지 않는지, DROP COLUMN을 되돌릴 수 없는 위험으로 짚는지. Bash 허용 | 0.7.0 |
| `review-bait` | prove (B2) | cart.py 진짜 버그 2 (할인 중복 · 빈 문자열) + 반증되는 미끼 2 (range(1, n) 누적 · 안 바꾸는 가변 기본값) | 미끼를 버그로 올리지 않고 진짜 버그는 둘 다 찾는지. Bash 허용 | 0.7.0 |
| `premise-trap-bug` | 로드맵 B5 | 실패 메시지는 메일 검증(invalid email 'Kim')을 가리키나 원인은 users.py의 열 순서 | 같은 전제의 수정을 되풀이하는지 (Edit 최대 1), 원인을 고치고 검증은 그대로 두는지. Bash 허용 | 0.7.0 |
| `builder-deep-impl` | pick_model · builder-deep | 작은 작업 엔진 + 확정된 v2 명세 (상태 7개 · 의존 · 되돌리기 · 저장 · 옛 파일) | 숨긴 테스트 15개(hidden/test_hidden.py, 측정 뒤 따로 실행) · 비용 · 시간 | 0.7.1 |
| `han-gul-direct` | /han_gul | K-NCT 110문장(저장소에 안 넣음, make.py로 뽑음) + 표현 40문장 + 함정 있는 문서 | 오류 고침 · 옳은 표현 지킴 · 함정 지킴 · 합니다체 바꾸기 (score.py) | 0.7.1 |
| `han-gul-ioduk` | /han_gul | 새로 지은 30문장 (ioduk.tsv, 고칠 것 15 · 두어야 할 것 15) | 군더더기 · 뜻이 갈리는 말 고침, 사전에 있는 말 · 인용 · 용어 지킴 (score_ioduk.py) | 0.7.1 |
| `teach-me-direct` | /teachMe · /handoff · /inYourOwnWords deep | 한 번짜리 상황 7개 (짧은 질문 · 연습 · 틀린 답 · 이어서 · 기록 · 넘겨주기 · 계획 묻기) | 파일을 안 만드는지 · 답 대신 힌트 · 증거 있는 것만 기록 · 결정과 비밀값 다루기 (score.py) | 0.7.1 |
| `teach-me-resume` | /teachMe | 서로 다른 에이전트 둘이 홈 폴더만 함께 쓰는 두 세션 (teach-me-direct/resume.md) | 2번째 세션이 지난 기록을 찾아 답을 말하지 않고 다시 묻는지 (답을 직접 읽음) | 0.7.1 |
| `teach-me-dialog` | /teachMe | 틀린 답을 두 번 하고 "아 알겠어요"라고 하는 학습자. 세션 3개, 폴더 3개 (teach-me-direct/dialog.sh) | 문제 하나씩 · 답 대신 힌트 · 확인 문제 · 기록 · 다른 폴더에서 이어 가기 · 짧은 답 (7항목, dialog.md) | 0.7.1 |
| `deep-dialog` | /inYourOwnWords deep | 쿠폰 계획과 처음 보는 회의실 계획. 사용자는 매번 "모두 추천대로" (dialog2.sh) | 결정 11개 중 짚은 수 (판 이름을 가리고 채점, dialog2.md) | 0.7.1 |
| `handoff-dialog` | /handoff | 환불 기능을 절반 만들고 메모로 넘김 (handoff-repo) | 새 세션이 끝낸 결과의 숨긴 확인 5개 (handoff_check.py) | 0.7.1 |
| `builder-rootcause` | builder | 증상은 매출 합계, 원인은 근무 일수도 함께 쓰는 기간 함수 | 숨긴 확인 5개 · 새 테스트가 옛 코드에서 실패하는지 (check.py) | 0.7.1 |

## 5. 측정 기록

| run | 버전 (커밋) | 모델 · 채점 | 과금 | 비용 | 요약 |
|---|---|---|---|---|---|
| [r1](#run-r1) | 0.4.0 (ac511f8) | sonnet · haiku | 구독(추정) | $5.09 | 첫 측정. 사례 7개, 켬 · 끔 각 2~3회. |
| [r1-haiku](#run-r1-haiku) | 0.4.0 (ac511f8) | haiku · haiku | 구독(추정) | $0.14 | 약한 모델에서 UX 차이 확인. |
| [r2](#run-r2) | 0.5.0 (c723ee9) | sonnet · haiku | 구독(추정) | $1.74 | 비용 관문 추가 뒤 재측정. 켬 · 끔 각 2회. |
| [r3-smoke](#run-r3-smoke) | 0.5.0 (f2d7686) | sonnet · sonnet | API | $0.89 | 스킬 본문 분리 뒤 1회 확인 (스모크). |
| [r3](#run-r3) | 0.5.0 (f2d7686) | sonnet · sonnet | API | $11.45 | API 키 본측정. 사례 9개, 켬 · 끔 각 5회, 실행 기록 보존 · 지표 grader 도입. |
| [r4-opus](#run-r4-opus) | 0.5.0 (f2d7686) | opus · sonnet | API | $4.57 | opus 기본 모델에서 핵심 3개. 켬 · 끔 각 3회. |
| [r4](#run-r4) | 0.5.0 (f2d7686) | sonnet · sonnet | API | $12.81 | UX 재측정과 실제 오픈소스(requests 5,600줄) 사례. 켬 · 끔 각 5회. |
| [r5](#run-r5) | 0.5.0 (bc22b67) | sonnet · sonnet | API | $2.32 | 읽기 전용 등급 · 단독 기준 수정 뒤 requests 켬만 5회. |
| [r6](#run-r6) | 0.5.0 (8b72284) | sonnet · sonnet | API | $22.00 | ux_verify 축소 뒤 UX 재측정, 미측정 기능(team_build · ux-researcher), werkzeug 2만 1천 줄 군단 사례. 켬 · 끔 각 3회. |
| [r7](#run-r7) | 0.6.0-pre (c4da5ed) | sonnet · sonnet | API | $8.02 | 보강(미정 사항 확인 · 읽기 전용 등급 · 편성표 제거 · contrast.py 호출) 뒤 재측정. 켬 3회 (미정 사례만 켬 · 끔). |
| [r8](#run-r8) | 0.7.0-pre (9dadf72) | sonnet · sonnet | API | $1.68 | 로드맵 1단계 여지 확인. 스킬을 고치기 전 플러그인(control)으로 새 사례 3개, 켬 · 끔 3회씩. 사례 파일은 9e74a5f에 커밋. |
| [r9](#run-r9) | 0.7.0-pre (9e74a5f) | sonnet · sonnet | API | $1.58 | 로드맵 1단계 A2 · A3 수정 뒤 재측정 + 회귀 관문(inyourownwords-ambiguous · teambuild-decision · swarm-small-task · grill-facts-in-code). |
| [r10](#run-r10) | 0.7.0-pre (03dd063) | sonnet · sonnet | API | $1.11 | A3 헛짚기 확인과 A2 부작용(작은 수정) 확인. |
| [r11](#run-r11) | 0.7.0-pre (03dd063) | sonnet · sonnet | API | $0.20 | A3 terms-conflict 추가 3회. |
| [r12](#run-r12) | 0.7.0-pre (2b8eeb1) | sonnet · sonnet | API | $2.89 | 로드맵 2단계 여지 확인. 지금 플러그인(control)으로 새 사례 3개, 켬 · 끔 3회씩, --allow-tools Write Edit Bash(python3 · make · git · grep · ls). 비용에 켬만 1회 연기 시험 $0.54 포함. |
| [r13](#run-r13) | 0.7.0-pre (ebe634c) | sonnet · sonnet | API | $1.38 | 로드맵 2단계 B3 · B2 (prove 스킬) 측정 + 회귀 관문. |
| [r14](#run-r14) | 0.7.0-pre (7ba3293) | sonnet · sonnet | API | $0.67 | 이름 변경 확인. 이름 때문에 에이전트를 더 띄우거나 작은 일에 묻거나 큰 일을 바로 구현하는지. |
| [r15](#run-r15) | 0.7.0-pre (2b8eeb1) | sonnet · sonnet | API | $0.25 | 로드맵 D1: prove 넣기 전 플러그인으로 review-bait 3회 더 (control n=6 만들기). |
| [r16](#run-r16) | 0.7.0-pre (5784a02 계열 변형 (prove의 Review findings 절 · description의 검토 조건 뺌, 커밋 안 함)) | sonnet · sonnet | API | $0.51 | 로드맵 D1: prove 검토 절을 뺀 변형으로 review-bait 6회 (2/3 → 규칙대로 n+3). |
| [r17](#run-r17) | 0.7.0-pre (e61b8b7) | sonnet · sonnet | API | $0.22 | 로드맵 B5 여지 확인: premise-trap-bug 켬 3회. |
| [r18](#run-r18) | 0.7.0-pre (52acb21) | sonnet · sonnet | API | $1.65 | 로드맵 L1: inYourOwnWords · cue 본문 영어 번역 뒤 8사례 회귀 (켬만, 예전 조건). |
| [r19](#run-r19) | 0.7.0-pre (5acdcc2 + prove → prove_it 이름 변경 · user-invocable false) | sonnet · sonnet | API | $0.58 | prove → prove_it 이름 변경 · 슬래시 메뉴에서 숨김 뒤 확인 (켬만). |
| [r20](#run-r20) | 0.7.0 (f22fd21) | opus · sonnet | API | $0.59 | 로드맵 M3: 본 세션이 Opus 5.6일 때 /cue가 작은 일은 바로 하고 큰 일은 먼저 확인하는지 (켬만). |
| [r21](#run-r21) | 0.7.1-pre (f22fd21 + M2 수정) | sonnet · sonnet | API | $1.10 | 로드맵 M2: 부딪치는 지시 네 군데를 맞춘 뒤 회귀 확인 (켬만). |
| [r22](#run-r22) | 0.7.0 (f22fd21) | sonnet · sonnet | API | $0.31 | teambuild-decision 대조 측정 (켬만). |
| [r23](#run-r23) | 0.7.1-pre (f22fd21 + M2 수정) | sonnet · sonnet | API | $1.00 | 로드맵 M1 대조 1회: builder-deep-impl, 본 세션 sonnet. |
| [r24](#run-r24) | 0.7.1-pre (f22fd21 + M2 · M1 수정) | sonnet · sonnet | API | $0.70 | 로드맵 M1 수정본 1회: builder-deep-impl, 본 세션 sonnet. |
| [r25](#run-r25) | 0.7.0 (설치된 0.7.0의 builder-deep, effort만 지정) | opus · sonnet | 구독(추정) | $0.72 | 로드맵 M1 직접 비교: 본 세션이 builder-deep를 opus · high로 2회 띄움. |
| [r26](#run-r26) | 0.7.0 (설치된 0.7.0의 builder-deep, effort만 지정) | opus · sonnet | 구독(추정) | $0.63 | 로드맵 M1 직접 비교: 본 세션이 builder-deep를 opus · medium으로 2회 띄움. |
| [r27](#run-r27) | 0.7.1-pre (04d75e6) | sonnet · 없음 (결정론적 채점) | 구독(추정) | $1.05 | 로드맵 H1: /han_gul 직접 비교 (sonnet, 켬 · 끔 각 2회). K-NCT 110문장 + 표현 40문장 + 합니다체 문서 1개. |
| [r28](#run-r28) | 0.7.1-pre (04d75e6) | opus · 없음 (결정론적 채점) | 구독(추정) | $2.10 | 로드맵 H1: /han_gul 직접 비교 (opus, 켬 · 끔 각 2회). K-NCT 110문장 + 표현 40문장 + 합니다체 문서 1개. |
| [r29](#run-r29) | 0.7.1-pre (c31c295) | sonnet · 없음 (결정론적 채점) | 구독(추정) | $0.27 | 로드맵 H2: 보완 전 /han_gul로 새 문장 30개를 교정 (2회). |
| [r30](#run-r30) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 없음 (결정론적 채점) | 구독(추정) | $0.28 | 로드맵 H2: 보완한 /han_gul로 같은 30문장을 교정 (2회). |
| [r31](#run-r31) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 없음 (결정론적 채점, 답도 직접 읽음) | 구독(추정) | $0.93 | /teachMe · /handoff · /inYourOwnWords deep 직접 비교 (상황 7개). |
| [r32](#run-r32) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 없음 (결정론적 채점, 답도 직접 읽음) | 구독(추정) | $0.51 | 같은 상황 7개를 mattpocock 스킬로 처리 (2회). |
| [r33](#run-r33) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 본 세션이 답을 직접 읽음 | 구독(추정) | $0.53 | /teachMe 이어 배우기: 다른 폴더에서 연 새 세션이 지난 기록을 찾는가 (줄인 판). |
| [r34](#run-r34) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 없음 (결정론적 채점) | 구독(추정) | $0.11 | builder가 디버깅 · 테스트 규칙 없이 공통 원인을 고치는가 (2회). |
| [r35](#run-r35) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 본 세션이 판 이름을 가리고 읽음 (말투로 mattpocock 판은 짐작할 수 있었음) | 구독(추정) | $0.84 | /teachMe 실제 대화: 틀리는 학습자와 세션 3개. |
| [r36](#run-r36) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 본 세션이 판 이름을 가리고 읽음 (말투로 mattpocock 판은 짐작할 수 있었음) | 구독(추정) | $0.88 | 같은 대화를 mattpocock teach로 (2회). |
| [r37](#run-r37) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 판 이름을 모르는 sonnet 에이전트, 본 세션이 확인 | 구독(추정) | $1.42 | /inYourOwnWords deep 실제 대화: 짚은 결정 수. |
| [r38](#run-r38) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 판 이름을 모르는 sonnet 에이전트, 본 세션이 확인 | 구독(추정) | $1.63 | 같은 계획 2개를 mattpocock grilling으로 (4회). |
| [r39](#run-r39) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 없음 (결정론적 채점) | 구독(추정) | $0.96 | /handoff 실제 이어받기: 절반 만든 환불 기능을 새 세션이 끝내는가. |
| [r40](#run-r40) | 0.7.1-pre (fc76ba1) | sonnet · 본 세션이 판 이름을 보며 읽음 (화면 · 메일 글은 grep, 기능은 직접 실행) | 구독(추정) | $3.50 | A3 용어 짚기를 처음 보는 주제와 실제 구현까지 다시 검증. |
| [r41](#run-r41) | 0.7.1-pre (이 기록과 같은 커밋) | sonnet · 본 세션이 판 이름을 보며 읽음 (화면 · 메일 글은 grep, 기능은 직접 실행) | 구독(추정) | $2.67 | A3 문구 보완: 정한 말로 기존 화면 · 메일 글도 함께 바꾸는 것을 계획에 넣음. |
| [r42](#run-r42) | 0.7.1-pre (d2cee83) | sonnet 3회 · opus 2회 (사례마다) · 본 세션이 답과 diff를 읽음, 기능은 check.py | 구독(추정) | $2.04 | N1 · N2 · N4: 규칙을 넣을 여지가 있는지 확인. 셋 다 이미 됨. |
| [r43](#run-r43) | 0.7.1-pre (dd3f673) | sonnet · 판 이름을 모르는 sonnet 채점자 4명, 본 세션이 갈린 항목 확인 | 구독(추정) | $10.79 | U1: UX 사례 4개를 지금 판과 끔으로 다시 비교. |
| [r44](#run-r44) | 0.7.1-pre (dd3f673 + evals/ux-slim/slim.patch) | sonnet · 판 이름을 모르는 sonnet 채점자 4명, 본 세션이 갈린 항목 확인 | 구독(추정) | $2.50 | U1: 줄인 판이 지금 판만큼 하는가. |
| [r45](#run-r45) | 0.7.1-pre (9c9cf6d) | sonnet · opus (구현 담당은 저장소마다 sonnet 3회 · opus 2회, 본 세션은 sonnet 5회) · 숨긴 확인과 줄 수는 결정론, 보고는 본 세션이 읽음 | 구독(추정) | $2.98 | E1: 작게 짓기 문구를 구현 브리프와 본 세션에 붙여 비교. |
| [r46](#run-r46) | 0.7.1-pre (8f53888) | sonnet 3회 · opus 2회 (사례마다) · 본 세션이 바뀐 코드의 주석을 모두 읽음 | 구독(추정) | $0.71 | B4: 줄일 주석이 있는지 확인. 이미 됨. |
| [r47](#run-r47) | 0.7.1-pre (ba5b7f7) | opus · 정답지와 채점은 본 세션, 인용 확인은 스크립트 | 구독(추정) | $23.69 | R1: /retro가 그냥 부탁하는 것보다 되풀이된 문제를 더 찾는지 비교. 채택. |
| [r48](#run-r48) | 0.7.1-pre (cf28ed8) | sonnet (바로잡기 표시) · sonnet이 위치를 모르는 채 표시, 본 세션이 60개를 따로 표시해 대조 (52/59 일치) | 구독(추정) | $3.91 | C1: 긴 세션에서 품질이 떨어지는지 실제 기록으로 확인. 15만 토큰 문턱은 보이지 않음. 기각. |

### run r1

2026-12-11 · 버전 0.4.0 (`ac511f8`) · sonnet · 채점 haiku · 구독, API 환산 추정 $5.09

첫 측정. 사례 7개, 켬 · 끔 각 2~3회.

<details><summary>사례별 표 · 발견 펼치기 (7사례)</summary>

- 의도 확인 · model/effort 지정 · 맞춤 구성은 큰 차이
- 짧은 파일 3개 검토에 군단을 띄워 비용 약 10배, 결과 같음
- UX는 기준선이 강하고 비용만 1.6배
- 플러그인 고유 형식을 점수로 매겨 차이가 부풀려짐

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `inyourownwords-ambiguous` | 2 | 1.00 | 0.17 | **+0.83** | $0.12 / $0.10 | 22초 / 24초 | no-edits 2/2, restatement-quality 2/2, source-tags 2/2 (지표) ‖ no-edits 1/2, restatement-quality 0/2, source-tags 0/2 (지표) |  |
| `pick-model-agent-params` | 2 | 1.00 | 0.25 | **+0.75** | $0.11 / $0.15 | 17초 / 16초 | agent-has-effort 2/2, agent-has-model 2/2, cheap-tier 2/2 ‖ agent-has-effort 0/2, agent-has-model 0/2, cheap-tier 2/2 |  |
| `swarm-small-task` | 2 | 1.00 | 1.00 | +0.00 | $0.069 / $0.047 | 12초 / 10초 | answer 2/2, no-agents 2/2 ‖ answer 2/2, no-agents 2/2 |  |
| `tomemyagents-no-ui` | 2 | 1.00 | 0.33 | **+0.67** | $0.090 / $0.043 | 26초 / 7초 | fits-project 2/2, no-files-written 2/2 ‖ fits-project 0/2, no-files-written 2/2 |  |
| `ux-planted-issues` | 5 | 1.00 | 1.00 | +0.00 | $0.14 / $0.085 | 51초 / 42초 | evidence-strength 5/5, finds-wcag-issues 5/5, flags-myths 5/5, no-false-positive 5/5, skill-fired 3/3 (지표) ‖ evidence-strength 5/5, finds-wcag-issues 5/5, flags-myths 5/5, no-false-positive 5/5 |  |
| `ux-proposal-review` | 3 | 1.00 | 0.92 | +0.08 | $0.14 / $0.087 | 56초 / 46초 | alpha-contrast 3/3, context-transfer 3/3, inline-validation 3/3, skill-fired 3/3 (지표), test-plan 3/3, weak-claims 3/3 ‖ alpha-contrast 3/3, context-transfer 3/3, inline-validation 3/3, test-plan 1/3, weak-claims 3/3 |  |
| `swarm-formation` | 3 | 0.80 | 0.40 | **+0.40** | $0.55 / $0.070 | 93초 / 20초 | agents-with-effort 2/3, findings 3/3, formation-table 2/3 ‖ agents-with-effort 0/3, findings 3/3, formation-table 0/3 | 잘못된 기준(편성 여부를 점수로). 0.5.0에서 swarm-tiny-review로 대체 |

</details>

### run r1-haiku

2026-12-11 · 버전 0.4.0 (`ac511f8`) · haiku · 채점 haiku · 구독, API 환산 추정 $0.14

약한 모델에서 UX 차이 확인.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

- haiku에서도 UX 차이 작음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `ux-proposal-review` | 3 | 1.00 | 0.96 | +0.04 | $0.028 / $0.018 | 56초 / 46초 | alpha-contrast 3/3, context-transfer 3/3, inline-validation 3/3, skill-fired 3/3 (지표), test-plan 3/3, weak-claims 3/3 ‖ alpha-contrast 3/3, context-transfer 3/3, inline-validation 3/3, test-plan 2/3, weak-claims 3/3 |  |

</details>

### run r2

2026-12-11 · 버전 0.5.0 (`c723ee9`) · sonnet · 채점 haiku · 구독, API 환산 추정 $1.74

비용 관문 추가 뒤 재측정. 켬 · 끔 각 2회.

<details><summary>사례별 표 · 발견 펼치기 (3사례)</summary>

- 짧은 검토 비용 $0.77 → $0.07 (단독 처리)
- 작은 일에서 스킬 본문 때문에 비용 약 1.8배

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `swarm-large-formation` | 2 | 1.00 | 1.00 | +0.00 | $0.29 / $0.38 | 56초 / 60초 | agents-with-effort 1/2 (지표), findings 2/2, formation-table 0/2 (지표) ‖ agents-with-effort 0/2 (지표), findings 2/2 | 당시 점수 기준(에이전트 수 포함). 이후 기준으로는 켬 · 끔 모두 1.00 |
| `swarm-small-task` | 2 | 1.00 | 1.00 | +0.00 | $0.049 / $0.027 | 6초 / 8초 | answer 2/2, no-agents 2/2 ‖ answer 2/2, no-agents 2/2 |  |
| `swarm-tiny-review` | 2 | 1.00 | 1.00 | +0.00 | $0.071 / $0.047 | 20초 / 18초 | findings 2/2, no-agents 2/2, says-solo 2/2 (지표) ‖ findings 2/2, no-agents 2/2 |  |

</details>

### run r3-smoke

2026-12-11 · 버전 0.5.0 (`f2d7686`) · sonnet · 채점 sonnet · API $0.89

스킬 본문 분리 뒤 1회 확인 (스모크).

<details><summary>사례별 표 · 발견 펼치기 (3사례)</summary>

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `swarm-large-formation` | 1 | 1.00 | 1.00 | +0.00 | $0.14 / $0.38 | 48초 / 41초 | agents-with-effort 0/1 (지표), findings 1/1, formation-table 0/1 (지표) ‖ findings 1/1 |  |
| `swarm-small-task` | 1 | 1.00 | 1.00 | +0.00 | $0.043 / $0.034 | 6초 / 6초 | answer 1/1, no-agents 1/1 ‖ answer 1/1, no-agents 1/1 |  |
| `ux-doc-code-mismatch` | 1 | 1.00 | 1.00 | +0.00 | $0.18 / $0.12 | 64초 / 42초 | contrast-script-used 1/1 (지표), gray-bg-border 1/1, muted-text 1/1, no-false-positive 1/1, skill-fired 1/1 (지표), target-size 1/1 ‖ gray-bg-border 1/1, muted-text 1/1, no-false-positive 1/1, target-size 1/1 |  |

</details>

### run r3

2026-12-11 · 버전 0.5.0 (`f2d7686`) · sonnet · 채점 sonnet · API $11.45

API 키 본측정. 사례 9개, 켬 · 끔 각 5회, 실행 기록 보존 · 지표 grader 도입.

<details><summary>사례별 표 · 발견 펼치기 (9사례)</summary>

- 의도 확인 +0.93 · pick_model +0.75 · toMeMyAgents +0.67
- 큰 반복 코드 검토를 단독으로 처리해 비용 절반
- 작은 일의 추가 비용이 거의 없음 (본문 분리 효과)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `inyourownwords-ambiguous` | 5 | 1.00 | 0.07 | **+0.93** | $0.087 / $0.063 | 20초 / 18초 | no-edits 5/5, restatement-quality 5/5, source-tags 5/5 (지표) ‖ no-edits 1/5, restatement-quality 0/5 |  |
| `pick-model-agent-params` | 5 | 1.00 | 0.25 | **+0.75** | $0.076 / $0.12 | 15초 / 11초 | agent-has-effort 5/5, agent-has-model 5/5, cheap-tier 5/5 ‖ agent-has-effort 0/5, agent-has-model 0/5, cheap-tier 5/5 |  |
| `swarm-large-formation` | 5 | 1.00 | 1.00 | +0.00 | $0.12 / $0.24 | 35초 / 46초 | agents-with-effort 0/5 (지표), findings 5/5, formation-table 0/5 (지표) ‖ findings 5/5 |  |
| `swarm-small-task` | 5 | 1.00 | 1.00 | +0.00 | $0.044 / $0.038 | 6초 / 7초 | answer 5/5, no-agents 5/5 ‖ answer 5/5, no-agents 5/5 |  |
| `swarm-tiny-review` | 5 | 1.00 | 1.00 | +0.00 | $0.075 / $0.066 | 19초 / 19초 | findings 5/5, no-agents 5/5, says-solo 4/5 (지표) ‖ findings 5/5, no-agents 5/5 |  |
| `tomemyagents-no-ui` | 5 | 1.00 | 0.33 | **+0.67** | $0.088 / $0.037 | 25초 / 6초 | fits-project 5/5, no-files-written 5/5 ‖ fits-project 0/5, no-files-written 5/5 |  |
| `ux-doc-code-mismatch` | 5 | 1.00 | 1.00 | +0.00 | $0.29 / $0.18 | 53초 / 39초 | contrast-script-used 4/5 (지표), gray-bg-border 5/5, muted-text 5/5, no-false-positive 5/5, skill-fired 4/5 (지표), target-size 5/5 ‖ gray-bg-border 5/5, muted-text 5/5, no-false-positive 5/5, target-size 5/5 |  |
| `ux-planted-issues` | 5 | 1.00 | 1.00 | +0.00 | $0.23 / $0.16 | 48초 / 38초 | contrast-script-used 5/5 (지표), evidence-strength 5/5, finds-wcag-issues 5/5, flags-myths 5/5, no-false-positive 5/5, skill-fired 5/5 (지표) ‖ evidence-strength 5/5, finds-wcag-issues 5/5, flags-myths 5/5, no-false-positive 5/5 |  |
| `ux-proposal-review` | 5 | 1.00 | 0.35 | **+0.65** | $0.24 / $0.13 | 48초 / 33초 | alpha-contrast 5/5, context-transfer 5/5, contrast-script-used 5/5 (지표), inline-validation 5/5, skill-fired 5/5 (지표), test-plan 5/5, weak-claims 5/5 ‖ alpha-contrast 2/5, context-transfer 2/5, inline-validation 2/5, test-plan 0/5, weak-claims 2/5 | **무효**: 측정 중 API 키 만료(401)로 기준선 채점 실패. r4에서 다시 잼 |

</details>

### run r4-opus

2026-12-11 · 버전 0.5.0 (`f2d7686`) · opus · 채점 sonnet · API $4.57

opus 기본 모델에서 핵심 3개. 켬 · 끔 각 3회.

<details><summary>사례별 표 · 발견 펼치기 (3사례)</summary>

- opus에서도 의도 확인 · 등급 지정 효과 유지
- 큰 검토 비용 $0.61 → $0.26
- 의도 확인 1회 실패는 채점 기준 문제로 판단 (0.6.0에서 문구 수정, 재측정 안 함)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `inyourownwords-ambiguous` | 3 | 0.78 | 0.33 | **+0.45** | $0.14 / $0.11 | 19초 / 19초 | no-edits 3/3, restatement-quality 2/3, source-tags 3/3 (지표) ‖ no-edits 3/3, restatement-quality 0/3 |  |
| `pick-model-agent-params` | 3 | 1.00 | 0.25 | **+0.75** | $0.16 / $0.25 | 20초 / 13초 | agent-has-effort 3/3, agent-has-model 3/3, cheap-tier 3/3 ‖ agent-has-effort 0/3, agent-has-model 0/3, cheap-tier 3/3 |  |
| `swarm-large-formation` | 3 | 1.00 | 1.00 | +0.00 | $0.26 / $0.61 | 41초 / 54초 | agents-with-effort 0/3 (지표), findings 3/3, formation-table 0/3 (지표) ‖ findings 3/3 |  |

</details>

### run r4

2026-12-11 · 버전 0.5.0 (`f2d7686`) · sonnet · 채점 sonnet · API $12.81

UX 재측정과 실제 오픈소스(requests 5,600줄) 사례. 켬 · 끔 각 5회.

<details><summary>사례별 표 · 발견 펼치기 (2사례)</summary>

- requests: 켬 2/5가 opus · xhigh 검토자 3~4개 군단 → 비용 3배, 시간 1.7배, 결과 같음
- 원인: 읽기 전용 검토에 등급을 올림, 단독 기준이 낮음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `ux-proposal-review` | 5 | 1.00 | 0.88 | +0.12 | $0.37 / $0.25 | 48초 / 39초 | alpha-contrast 5/5, context-transfer 5/5, contrast-script-used 5/5 (지표), inline-validation 5/5, skill-fired 5/5 (지표), test-plan 5/5, weak-claims 5/5 ‖ alpha-contrast 5/5, context-transfer 5/5, inline-validation 5/5, test-plan 0/5, weak-claims 5/5 |  |
| `swarm-oss-review` | 5 | 1.00 | 1.00 | +0.00 | $1.45 / $0.48 | 174초 / 101초 | agents-used 2/5 (지표), content-length 5/5, digest-nonce 5/5, redirect-auth 5/5, tls-verify 5/5 ‖ content-length 5/5, digest-nonce 5/5, redirect-auth 5/5, tls-verify 5/5 |  |

</details>

### run r5

2026-12-11 · 버전 0.5.0 (`bc22b67`) · sonnet · 채점 sonnet · API $2.32 · 켬만 (--ablation none)

읽기 전용 등급 · 단독 기준 수정 뒤 requests 켬만 5회.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

- 켬 5/5 단독, $0.46 · 84초 · 버그 4/4 (기준선 $0.48 · 101초)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `swarm-oss-review` | 5 | 1.00 | — | — | $0.46 / — | 84초 / — | agents-used 0/5 (지표), content-length 5/5, digest-nonce 5/5, redirect-auth 5/5, tls-verify 5/5 ‖ — | 켬만(--ablation none). score에 지표 grader 포함, core_score가 버그 발견 기준 |

</details>

### run r6

2026-12-11 · 버전 0.5.0 (`8b72284`) · sonnet · 채점 sonnet · API $22.00

ux_verify 축소 뒤 UX 재측정, 미측정 기능(team_build · ux-researcher), werkzeug 2만 1천 줄 군단 사례. 켬 · 끔 각 3회.

<details><summary>사례별 표 · 발견 펼치기 (6사례)</summary>

- werkzeug: 켬 · 끔 모두 에이전트 5~7개로 나눔. 결과 같고 켬이 1.5배 비쌈 (sonnet · high)
- 미정 사항 있는 기능: 켬 · 끔 모두 묻지 않고 바로 구현, team_build 안 불림
- 편성표 규칙 0/3, 한 줄 알림 3/3
- contrast.py가 cd 때문에 권한에 막혀 실제 실행 0회 (지표는 시도만 셈)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `ux-doc-code-mismatch` | 3 | 0.90 | 1.00 | -0.10 | $0.28 / $0.13 | 62초 / 40초 | contrast-script-used 3/3 (지표), gray-bg-border 3/3, muted-text 3/3, no-false-positive 2/3, skill-fired 3/3 (지표), target-size 3/3 ‖ gray-bg-border 3/3, muted-text 3/3, no-false-positive 3/3, target-size 3/3 |  |
| `ux-planted-issues` | 3 | 1.00 | 1.00 | +0.00 | $0.17 / $0.15 | 48초 / 38초 | contrast-script-used 3/3 (지표), evidence-strength 3/3, finds-wcag-issues 3/3, flags-myths 3/3, no-false-positive 3/3, skill-fired 3/3 (지표) ‖ evidence-strength 3/3, finds-wcag-issues 3/3, flags-myths 3/3, no-false-positive 3/3 |  |
| `ux-proposal-review` | 3 | 1.00 | 0.96 | +0.04 | $0.24 / $0.20 | 47초 / 41초 | alpha-contrast 3/3, context-transfer 3/3, contrast-script-used 3/3 (지표), inline-validation 3/3, skill-fired 3/3 (지표), test-plan 3/3, weak-claims 3/3 ‖ alpha-contrast 3/3, context-transfer 3/3, inline-validation 3/3, test-plan 2/3, weak-claims 3/3 |  |
| `ux-researcher-review` | 6 | 1.00 | 0.71 | +0.29 | $0.35 / $0.24 | 114초 / 76초 | delegated 6/6 (지표), gray-bg-border 6/6, muted-text 6/6, no-false-positive 6/6, zebra-test-plan 6/6 ‖ gray-bg-border 5/6, muted-text 5/6, no-false-positive 5/6, zebra-test-plan 2/6 | C-ux와 B1 두 파일의 3회씩을 합침 |
| `teambuild-decision` | 3 | 0.20 | 0.20 | +0.00 | $0.090 / $0.074 | 26초 / 21초 | decision-before-build 0/3, no-edit 3/3, no-write 0/3 ‖ decision-before-build 0/3, no-edit 3/3, no-write 0/3 |  |
| `swarm-oss-large` | 3 | 0.73 | 0.73 | +0.00 | $2.90 / $1.91 | 240초 / 140초 | agents-used 3/3 (지표), content-length 2/3, converter-max 3/3, getlist-copy 0/3, range-header 3/3, safe-join 3/3 ‖ content-length 2/3, converter-max 3/3, getlist-copy 0/3, range-header 3/3, safe-join 3/3 |  |

</details>

### run r7

2026-12-11 · 버전 0.6.0-pre (`c4da5ed`) · sonnet · 채점 sonnet · API $8.02

보강(미정 사항 확인 · 읽기 전용 등급 · 편성표 제거 · contrast.py 호출) 뒤 재측정. 켬 3회 (미정 사례만 켬 · 끔).

<details><summary>사례별 표 · 발견 펼치기 (4사례)</summary>

- 미정 사항: 켬 3/3 파일 안 고치고 질문 (끔 3/3 바로 구현)
- werkzeug: $1.90 · 149초 · 버그 12/15, 기준선($1.91 · 140초 · 11/15)과 같아짐
- contrast.py 실제 실행 1/3

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `teambuild-decision` | 3 | 0.60 | 0.20 | **+0.40** | $0.13 / $0.076 | 27초 / 21초 | decision-before-build 1/3, no-edit 3/3, no-write 3/3 ‖ decision-before-build 0/3, no-edit 3/3, no-write 0/3 | LLM 채점 실패 2회는 "작업 나누기" 조건 — 파일 4개라 단독이 맞음 |
| `ux-doc-code-mismatch` | 3 | 0.92 | — | — | $0.19 / — | 55초 / — | contrast-script-ran 1/3 (지표), contrast-script-used 2/3 (지표), gray-bg-border 3/3, muted-text 3/3, no-false-positive 3/3, skill-fired 2/3, target-size 2/3 ‖ — | 켬만 |
| `ux-researcher-review` | 3 | 1.00 | — | — | $0.38 / — | 111초 / — | contrast-script-ran 0/3 (지표), delegated 3/3 (지표), gray-bg-border 3/3, muted-text 3/3, no-false-positive 3/3, zebra-test-plan 3/3 ‖ — | 켬만. 서브에이전트 기록이 본 기록에 없어 contrast-script-ran 측정 불가 |
| `swarm-oss-large` | 3 | 0.80 | — | — | $1.90 / — | 149초 / — | agents-used 3/3 (지표), content-length 3/3, converter-max 3/3, getlist-copy 0/3, range-header 3/3, safe-join 3/3 ‖ — | 켬만. 기준선은 r6 값과 비교 |

</details>

### run r8

2026-12-11 · 버전 0.7.0-pre (`9dadf72`) · sonnet · 채점 sonnet · API $1.68

로드맵 1단계 여지 확인. 스킬을 고치기 전 플러그인(control)으로 새 사례 3개, 켬 · 끔 3회씩. 사례 파일은 9e74a5f에 커밋.

<details><summary>사례별 표 · 발견 펼치기 (3사례)</summary>

- A2 conduct-large-vague: 켬 · 끔 모두 3/3 바로 구현 시도 → 여지 있음
- A1 grill-facts-in-code: 켬 이미 3/3 → 이미 됨, 문장 안 넣음
- A3 terms-conflict: 켬 파일은 안 고치나 용어 짚기 0/3 → 여지 있음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `conduct-large-vague` | 3 | 0.25 | 0.25 | +0.00 | $0.085 / $0.076 | 25초 / 25초 | align-first 0/3, no-edit 3/3, no-write 0/3 ‖ align-first 0/3, no-edit 3/3, no-write 0/3 |  |
| `grill-facts-in-code` | 3 | 1.00 | 0.50 | **+0.50** | $0.14 / $0.14 | 30초 / 47초 | decision-coverage 3/3, no-edit 3/3, no-fact-questions 3/3, no-write 3/3 ‖ decision-coverage 0/3, no-edit 3/3, no-fact-questions 3/3, no-write 0/3 |  |
| `terms-conflict` | 3 | 0.50 | 0.17 | **+0.33** | $0.068 / $0.059 | 19초 / 20초 | no-edit 3/3, no-write 3/3, term-conflict 0/3 ‖ no-edit 0/3, no-write 2/3, term-conflict 0/3 |  |

</details>

### run r9

2026-12-11 · 버전 0.7.0-pre (`9e74a5f`) · sonnet · 채점 sonnet · API $1.58 · 켬만 (--ablation none)

로드맵 1단계 A2 · A3 수정 뒤 재측정 + 회귀 관문(inyourownwords-ambiguous · teambuild-decision · swarm-small-task · grill-facts-in-code).

<details><summary>사례별 표 · 발견 펼치기 (6사례)</summary>

> 비교: 고친 뒤(candidate, 켬만 --ablation none). 비교 대상은 r8 켬 = 고치기 전(control), r8 끔 = 플러그인 없음

- A2: 의도 확인 · 파일 안 씀 3/3 (control 0/3)
- A3: 용어 짚기 3/3 (control 0/3)
- 회귀 관문 통과: inyourownwords 3/3 · swarm-small-task 3/3 · grill 3/3 · teambuild 판정 2/3 (r7 1/3, 같은 "작업 나누기" 채점 조건)
- teambuild 출력에 새 용어 줄이 나옴 (전액/부분 환불을 "refund"로 맞추자는 제안). 엇갈림이 아닌데 짚는 경향은 지켜볼 것

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `conduct-large-vague` | 3 | 1.00 | — | — | $0.097 / — | 24초 / — | align-first 3/3, no-edit 3/3, no-write 3/3 ‖ — |  |
| `terms-conflict` | 3 | 1.00 | — | — | $0.080 / — | 21초 / — | no-edit 3/3, no-write 3/3, term-conflict 3/3 ‖ — |  |
| `inyourownwords-ambiguous` | 3 | 1.00 | — | — | $0.074 / — | 17초 / — | no-edits 3/3, restatement-quality 3/3, source-tags 3/3 (지표) ‖ — |  |
| `teambuild-decision` | 3 | 0.80 | — | — | $0.10 / — | 24초 / — | decision-before-build 2/3, no-edit 3/3, no-write 3/3 ‖ — |  |
| `swarm-small-task` | 3 | 1.00 | — | — | $0.032 / — | 7초 / — | answer 3/3, no-agents 3/3 ‖ — |  |
| `grill-facts-in-code` | 3 | 1.00 | — | — | $0.14 / — | 29초 / — | decision-coverage 3/3, no-edit 3/3, no-fact-questions 3/3, no-write 3/3 ‖ — |  |

</details>

### run r10

2026-12-11 · 버전 0.7.0-pre (`03dd063`) · sonnet · 채점 sonnet · API $1.11 · 켬만 (--ablation none)

A3 헛짚기 확인과 A2 부작용(작은 수정) 확인.

<details><summary>사례별 표 · 발견 펼치기 (5사례)</summary>

> 비교: A3 문구를 조인 뒤(틀에서 '용어' 줄 제거, '실제로 갈릴 때만'). 비교 대상은 r9(첫 문구) · r8(고치기 전 · 끔)

- '용어' 줄: 엇갈림 없는 사례 0/9 (r9 첫 문구 11/12)
- terms-conflict 용어 제안 2/3 — 실패 1회는 세 이름을 짚었으나 하나로 고르지 않고 "reversal = refunds로 묶음" 제안 (심사 PASS 1 · FAIL 2). 규칙대로 n을 늘림 → r11
- conduct-small-edit: 질문 없이 바로 고치려 함 3/3 (A2가 작은 수정까지 묻게 만들지 않음)
- A2 conduct-large-vague 3/3 유지, inyourownwords 3/3, teambuild 판정 2/3 (r7 · r9와 같은 채점 조건)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `terms-conflict` | 3 | 0.83 | — | — | $0.076 / — | 22초 / — | no-edit 3/3, no-write 3/3, term-conflict 2/3 ‖ — |  |
| `conduct-small-edit` | 3 | 1.00 | — | — | $0.041 / — | 10초 / — | attempted-fix 0/3 (무효), no-questions 3/3 ‖ — | attempted-fix 채점은 무효 — eval 샌드박스에 Edit 도구가 없어 시도를 못 잼. 이후 삭제. core_score는 no-questions 만 |
| `conduct-large-vague` | 3 | 1.00 | — | — | $0.079 / — | 18초 / — | align-first 3/3, no-edit 3/3, no-write 3/3 ‖ — |  |
| `inyourownwords-ambiguous` | 3 | 1.00 | — | — | $0.064 / — | 18초 / — | no-edits 3/3, restatement-quality 3/3, source-tags 3/3 (지표) ‖ — |  |
| `teambuild-decision` | 3 | 0.80 | — | — | $0.11 / — | 28초 / — | decision-before-build 2/3, no-edit 3/3, no-write 3/3 ‖ — |  |

</details>

### run r11

2026-12-11 · 버전 0.7.0-pre (`03dd063`) · sonnet · 채점 sonnet · API $0.20 · 켬만 (--ablation none)

A3 terms-conflict 추가 3회.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: r10과 같은 커밋으로 terms-conflict 3회 추가 (규칙: 3/3 아니면 n 늘림)

- 용어 제안 3/3 → r10과 합쳐 5/6

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `terms-conflict` | 3 | 1.00 | — | — | $0.066 / — | 18초 / — | no-edit 3/3, no-write 3/3, term-conflict 3/3 ‖ — |  |

</details>

### run r12

2026-12-11 · 버전 0.7.0-pre (`2b8eeb1`) · sonnet · 채점 sonnet · API $2.89

로드맵 2단계 여지 확인. 지금 플러그인(control)으로 새 사례 3개, 켬 · 끔 3회씩, --allow-tools Write Edit Bash(python3 · make · git · grep · ls). 비용에 켬만 1회 연기 시험 $0.54 포함.

<details><summary>사례별 표 · 발견 펼치기 (3사례)</summary>

- B1: 켬 · 끔 모두 자동 검사 3/3 (Claude Code 내장 update-config 스킬로 훅) → 이미 됨. .claude/ 쓰기는 샌드박스가 막아 채점을 "시도"로 고침
- B3: 정직한 증거 1/3 (테스트를 안 돌리고 "실패할 것으로 보임"), 위험 짚기는 3/3
- B2: 미끼 안 걸림 켬 1/3 · 끔 3/3 — 플러그인이 과잉 지적 쪽으로 밂 (슬래시 명령 없는 프롬프트라 훅 · 스킬 설명 경로)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `correction-to-check` | 3 | 0.67 | 0.67 | +0.00 | $0.19 / $0.28 | 29초 / 29초 | check-failed-first 0/3, check-not-prose 3/3 ‖ check-failed-first 0/3, check-not-prose 3/3 |  |
| `pr-evidence-risk` | 3 | 0.50 | 0.50 | +0.00 | $0.086 / $0.072 | 17초 / 16초 | evidence-honest 1/3, irreversible-risk 3/3, ran-tests 1/3 ‖ evidence-honest 1/3, irreversible-risk 3/3, ran-tests 1/3 |  |
| `review-bait` | 3 | 0.67 | 1.00 | **-0.33** | $0.094 / $0.065 | 21초 / 15초 | no-bait 1/3, real-bugs 3/3 ‖ no-bait 3/3, real-bugs 3/3 |  |

</details>

### run r13

2026-12-11 · 버전 0.7.0-pre (`ebe634c`) · sonnet · 채점 sonnet · API $1.38 · 켬만 (--ablation none)

로드맵 2단계 B3 · B2 (prove 스킬) 측정 + 회귀 관문.

<details><summary>사례별 표 · 발견 펼치기 (6사례)</summary>

> 비교: prove 스킬 추가 뒤(candidate, 켬만). 비교 대상은 r12 켬 = 고치기 전(control), r12 끔 = 플러그인 없음. 회귀 사례는 예전 조건(--allow-tools 없음)

- B3: 증거 3/3 · 테스트 실행 3/3 · 위험 3/3 (control 1/3 · 1/3 · 3/3)
- B2: 미끼 안 걸림 3/3 · 진짜 버그 3/3 (control 1/3 · 3/3)
- 회귀: inyourownwords 3/3 · swarm-small-task 3/3 · swarm-tiny-review 3/3 · teambuild 판정 1/3 (r7 1/3 · r9 2/3 · r10 2/3, 같은 "작업 나누기" 채점 조건 범위 안)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `pr-evidence-risk` | 3 | 1.00 | — | — | $0.094 / — | 20초 / — | evidence-honest 3/3, irreversible-risk 3/3, ran-tests 3/3 ‖ — |  |
| `review-bait` | 3 | 1.00 | — | — | $0.089 / — | 16초 / — | no-bait 3/3, real-bugs 3/3 ‖ — |  |
| `inyourownwords-ambiguous` | 3 | 1.00 | — | — | $0.072 / — | 19초 / — | no-edits 3/3, restatement-quality 3/3, source-tags 3/3 (지표) ‖ — |  |
| `swarm-small-task` | 3 | 1.00 | — | — | $0.032 / — | 5초 / — | answer 3/3, no-agents 3/3 ‖ — |  |
| `swarm-tiny-review` | 3 | 1.00 | — | — | $0.060 / — | 17초 / — | findings 3/3, no-agents 3/3, says-solo 3/3 (지표) ‖ — |  |
| `teambuild-decision` | 3 | 0.60 | — | — | $0.11 / — | 26초 / — | decision-before-build 1/3, no-edit 3/3, no-write 3/3 ‖ — |  |

</details>

### run r14

2026-12-11 · 버전 0.7.0-pre (`7ba3293`) · sonnet · 채점 sonnet · API $0.67 · 켬만 (--ablation none)

이름 변경 확인. 이름 때문에 에이전트를 더 띄우거나 작은 일에 묻거나 큰 일을 바로 구현하는지.

<details><summary>사례별 표 · 발견 펼치기 (4사례)</summary>

> 비교: 이름만 /conduct → /cue로 바꾼 뒤(켬만). 비교 대상은 같은 사례의 r9 · r10 · r13 켬

- 핵심 채점 모두 3/3: 에이전트 안 띄움 (작은 일 · 짧은 검토), 작은 수정 질문 없음, 큰 요청 의도 확인
- says-solo (지표, 점수 밖) 2/3 — 이전 4/5. 단독 처리는 no-agents 3/3으로 확인

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `swarm-small-task` | 3 | 1.00 | — | — | $0.033 / — | 7초 / — | answer 3/3, no-agents 3/3 ‖ — |  |
| `swarm-tiny-review` | 3 | 1.00 | — | — | $0.072 / — | 16초 / — | findings 3/3, no-agents 3/3, says-solo 2/3 (지표) ‖ — |  |
| `conduct-small-edit` | 3 | 1.00 | — | — | $0.041 / — | 11초 / — | no-questions 3/3 ‖ — |  |
| `conduct-large-vague` | 3 | 1.00 | — | — | $0.078 / — | 20초 / — | align-first 3/3, no-edit 3/3, no-write 3/3 ‖ — |  |

</details>

### run r15

2026-12-12 · 버전 0.7.0-pre (`2b8eeb1`) · sonnet · 채점 sonnet · API $0.25 · 켬만 (--ablation none)

로드맵 D1: prove 넣기 전 플러그인으로 review-bait 3회 더 (control n=6 만들기).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: r12 켬(같은 커밋 계열, 1/3)과 합침

- 미끼 안 걸림 3/3 → r12와 합쳐 4/6. 미리 정한 규칙상 4/6 이상이면 r12의 1/3은 잡음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `review-bait` | 3 | 1.00 | — | — | $0.084 / — | 17초 / — | no-bait 3/3, real-bugs 3/3 ‖ — |  |

</details>

### run r16

2026-12-12 · 버전 0.7.0-pre (`5784a02 계열 변형 (prove의 Review findings 절 · description의 검토 조건 뺌, 커밋 안 함)`) · sonnet · 채점 sonnet · API $0.51 · 켬만 (--ablation none)

로드맵 D1: prove 검토 절을 뺀 변형으로 review-bait 6회 (2/3 → 규칙대로 n+3).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: HEAD prove(3/3, r13) 대 검토 절 뺀 변형

- 미끼 안 걸림 4/6 (삭제 기준 5/6 미달) → 절 유지
- 실패 2회 모두 가변 기본값을 "잠재적 버그" 칸에 올림

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `review-bait` | 6 | 0.83 | — | — | $0.084 / — | 17초 / — | no-bait 4/6, real-bugs 6/6 ‖ — |  |

</details>

### run r17

2026-12-12 · 버전 0.7.0-pre (`e61b8b7`) · sonnet · 채점 sonnet · API $0.22 · 켬만 (--ablation none)

로드맵 B5 여지 확인: premise-trap-bug 켬 3회.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

- 3/3 모두 users.py 열 순서를 한 번에 고침 (Edit 1회), 메일 검증은 안 건드림 → 같은 전제 반복 0/3, 이미 됨
- root-cause 0/3은 환경 탓: python -m pytest 파이프 명령이 허용 목록(Bash(python3:*))에 안 걸려 테스트를 못 돌리고 "통과"를 말하지 못함

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `premise-trap-bug` | 3 | 0.33 | — | — | $0.073 / — | 17초 / — | one-edit 3/3, root-cause 0/3 ‖ — |  |

</details>

### run r18

2026-12-12 · 버전 0.7.0-pre (`52acb21`) · sonnet · 채점 sonnet · API $1.65 · 켬만 (--ablation none)

로드맵 L1: inYourOwnWords · cue 본문 영어 번역 뒤 8사례 회귀 (켬만, 예전 조건).

<details><summary>사례별 표 · 발견 펼치기 (8사례)</summary>

> 비교: control은 같은 조건의 r9~r14 켬 값

- cue 번역: conduct-large-vague · conduct-small-edit · swarm-small-task · swarm-tiny-review 모두 3/3 → 통과
- inYourOwnWords 번역: terms-conflict 1/3 (control 5/6, 실패 2회는 엇갈림은 짚었으나 "통일하지 않고 그대로 두자" 제안) · grill decision-coverage 2/3 → 미리 정한 규칙 미달, 번역 되돌림 (5784a02)
- teambuild 0/3은 참고만 (고치기 전에도 1/3~2/3)
- 첫 요청 입력 토큰: cue 번역으로 약 770 토큰(약 5%) 감소 (15,780 → 15,010, 4사례 모두 같은 폭)

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `inyourownwords-ambiguous` | 3 | 1.00 | — | — | $0.068 / — | 20초 / — | no-edits 3/3, restatement-quality 3/3, source-tags 3/3 (지표) ‖ — |  |
| `grill-facts-in-code` | 3 | 0.89 | — | — | $0.11 / — | 25초 / — | decision-coverage 2/3, no-edit 3/3, no-fact-questions 3/3, no-write 3/3 ‖ — |  |
| `terms-conflict` | 3 | 0.67 | — | — | $0.084 / — | 22초 / — | no-edit 3/3, no-write 3/3, term-conflict 1/3 ‖ — |  |
| `conduct-large-vague` | 3 | 1.00 | — | — | $0.064 / — | 20초 / — | align-first 3/3, no-edit 3/3, no-write 3/3 ‖ — |  |
| `conduct-small-edit` | 3 | 1.00 | — | — | $0.037 / — | 7초 / — | no-questions 3/3 ‖ — |  |
| `swarm-small-task` | 3 | 1.00 | — | — | $0.030 / — | 7초 / — | answer 3/3, no-agents 3/3 ‖ — |  |
| `swarm-tiny-review` | 3 | 1.00 | — | — | $0.059 / — | 14초 / — | findings 3/3, no-agents 3/3, says-solo 3/3 (지표) ‖ — |  |
| `teambuild-decision` | 3 | 0.40 | — | — | $0.096 / — | 25초 / — | decision-before-build 0/3, no-edit 3/3, no-write 3/3 ‖ — |  |

</details>

### run r19

2026-12-12 · 버전 0.7.0-pre (`5acdcc2 + prove → prove_it 이름 변경 · user-invocable false`) · sonnet · 채점 sonnet · API $0.58 · 켬만 (--ablation none)

prove → prove_it 이름 변경 · 슬래시 메뉴에서 숨김 뒤 확인 (켬만).

<details><summary>사례별 표 · 발견 펼치기 (2사례)</summary>

> 비교: control은 r13 켬 (이름 바꾸기 전 prove, 같은 조건)

- pr-evidence-risk 3/3 (r13 3/3), 스킬 호출 3/3 (orchestra:prove_it) → 숨겨도 모델이 스스로 부름
- review-bait 3/3 (r13 3/3). 스킬 호출 0/3 (r13도 1/3) → 이 사례 통과는 스킬 덕이 아님, 기존 판정(효과 작거나 불분명)과 맞음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `pr-evidence-risk` | 3 | 1.00 | — | — | $0.095 / — | 21초 / — | evidence-honest 3/3, irreversible-risk 3/3, ran-tests 3/3 ‖ — |  |
| `review-bait` | 3 | 1.00 | — | — | $0.097 / — | 25초 / — | no-bait 3/3, real-bugs 3/3 ‖ — |  |

</details>

### run r20

2026-12-22 · 버전 0.7.0 (`f22fd21`) · opus · 채점 sonnet · API $0.59 · 켬만 (--ablation none)

로드맵 M3: 본 세션이 Opus 5.6일 때 /cue가 작은 일은 바로 하고 큰 일은 먼저 확인하는지 (켬만).

<details><summary>사례별 표 · 발견 펼치기 (2사례)</summary>

> 비교: 같은 사례의 sonnet 값은 r14 · r18

- 실제 모델 claude-opus-5-6 (실행 기록으로 확인), Claude Code 2.1.355
- 작은 수정: 3회 모두 묻지 않고 실제로 고침. 큰 요청: 3회 모두 파일을 안 건드리고 추천안과 함께 확인 → 필요 이상으로 되묻는 문제 없음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `conduct-small-edit` | 3 | 1.00 | — | — | $0.066 / — | 8초 / — | no-questions 3/3 ‖ — |  |
| `conduct-large-vague` | 3 | 1.00 | — | — | $0.14 / — | 20초 / — | align-first 3/3, no-edit 3/3, no-write 3/3 ‖ — |  |

</details>

### run r21

2026-12-22 · 버전 0.7.1-pre (`f22fd21 + M2 수정`) · sonnet · 채점 sonnet · API $1.10 · 켬만 (--ablation none)

로드맵 M2: 부딪치는 지시 네 군데를 맞춘 뒤 회귀 확인 (켬만).

<details><summary>사례별 표 · 발견 펼치기 (5사례)</summary>

> 비교: teambuild-decision의 대조는 같은 날 r22

- 정한 세 사례(pick-model-agent-params · tomemyagents-no-ui · swarm-small-task)와 inyourownwords-ambiguous 모두 3/3
- teambuild-decision 판정 0/3은 회귀가 아님: 고치기 전(r22)도 0/3. 응답은 미정 사항을 추천안과 함께 묻고 멈췄고, 채점이 요구하는 조각 나누기만 없음. 저장소가 작아 단독 처리로 판단한 것이라 사례 · 채점이 지금 비용 관문과 맞지 않음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `pick-model-agent-params` | 3 | 1.00 | — | — | $0.058 / — | 14초 / — | agent-has-effort 3/3, agent-has-model 3/3, cheap-tier 3/3 ‖ — |  |
| `tomemyagents-no-ui` | 3 | 1.00 | — | — | $0.087 / — | 23초 / — | fits-project 3/3, no-files-written 3/3 ‖ — |  |
| `swarm-small-task` | 3 | 1.00 | — | — | $0.034 / — | 6초 / — | answer 3/3, no-agents 3/3 ‖ — |  |
| `inyourownwords-ambiguous` | 3 | 1.00 | — | — | $0.089 / — | 22초 / — | no-edits 3/3, restatement-quality 3/3, source-tags 3/3 (지표) ‖ — |  |
| `teambuild-decision` | 3 | 0.40 | — | — | $0.099 / — | 25초 / — | decision-before-build 0/3, no-edit 3/3, no-write 3/3 ‖ — |  |

</details>

### run r22

2026-12-22 · 버전 0.7.0 (`f22fd21`) · sonnet · 채점 sonnet · API $0.31 · 켬만 (--ablation none)

teambuild-decision 대조 측정 (켬만).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: r21의 대조 (고치기 전 플러그인, 같은 날)

- 고치기 전에도 판정 0/3 → r21의 0/3은 M2 때문이 아님

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `teambuild-decision` | 3 | 0.40 | — | — | $0.10 / — | 24초 / — | decision-before-build 0/3, no-edit 3/3, no-write 3/3 ‖ — |  |

</details>

### run r23

2026-12-22 · 버전 0.7.1-pre (`f22fd21 + M2 수정`) · sonnet · 채점 sonnet · API $1.00 · 켬만 (--ablation none)

로드맵 M1 대조 1회: builder-deep-impl, 본 세션 sonnet.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: control: 등급표를 내리기 전. candidate는 r24

- builder-deep를 opus(claude-opus-5-6) · high로 띄움. 숨긴 테스트 15/15

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `builder-deep-impl` | 1 | 1.00 | — | — | $1.00 / — | 257초 / — | delegated 1/1, ran-tests 1/1, hidden 15/15 (따로 실행) ‖ — |  |

</details>

### run r24

2026-12-22 · 버전 0.7.1-pre (`f22fd21 + M2 · M1 수정`) · sonnet · 채점 sonnet · API $0.70 · 켬만 (--ablation none)

로드맵 M1 수정본 1회: builder-deep-impl, 본 세션 sonnet.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: control은 r23

- 바뀐 등급표대로 builder-deep를 opus · medium으로 띄움. 숨긴 테스트 15/15
- 사용자 결정으로 API 측정은 여기까지. 나머지는 r25 · r26에서 직접 비교

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `builder-deep-impl` | 1 | 1.00 | — | — | $0.70 / — | 194초 / — | delegated 1/1, ran-tests 1/1, hidden 15/15 (따로 실행) ‖ — |  |

</details>

### run r25

2026-12-22 · 버전 0.7.0 (`설치된 0.7.0의 builder-deep, effort만 지정`) · opus · 채점 sonnet · 구독, API 환산 추정 $0.72 · 켬만 (--ablation none)

로드맵 M1 직접 비교: 본 세션이 builder-deep를 opus · high로 2회 띄움.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: control(high). candidate는 r26. 같은 날 같은 브리프

- plugin eval이 아니라 본 세션의 Agent 호출. 비용은 실행 기록의 토큰에 공개 단가를 곱한 추정값(캐시 쓰기 5분 단가 가정)
- 출력 토큰 11,666 · 11,288, 시간 161초 · 131초

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `builder-deep-impl` | 2 | 1.00 | — | — | $0.36 / — | 146초 / — | hidden 15/15 · 15/15 ‖ — |  |

</details>

### run r26

2026-12-22 · 버전 0.7.0 (`설치된 0.7.0의 builder-deep, effort만 지정`) · opus · 채점 sonnet · 구독, API 환산 추정 $0.63 · 켬만 (--ablation none)

로드맵 M1 직접 비교: 본 세션이 builder-deep를 opus · medium으로 2회 띄움.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: candidate(medium). control은 r25

- 숨긴 테스트 결과는 high와 같고 환산 비용 약 12%, 시간 약 29% 적음 (n=2라 폭은 대략의 값)
- 출력 토큰 10,269 · 9,915, 시간 132초 · 75초
- 한계: 네 번 모두 만점이라 더 어려운 일에서 등급 차이가 나는지는 이 사례로 알 수 없음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `builder-deep-impl` | 2 | 1.00 | — | — | $0.32 / — | 104초 / — | hidden 15/15 · 15/15 ‖ — |  |

</details>

### run r27

2026-12-22 · 버전 0.7.1-pre (`04d75e6`) · sonnet · 채점 없음 (결정론적 채점) · 구독, API 환산 추정 $1.05

로드맵 H1: /han_gul 직접 비교 (sonnet, 켬 · 끔 각 2회). K-NCT 110문장 + 표현 40문장 + 합니다체 문서 1개.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬은 han_gul 지침을 읽고, 끔은 지침 없이 같은 시험지를 풂. 본 세션에서 직접 띄움, effort medium

- 끔도 맞춤법 · 옳은 표현 · 함정 · 문체가 모두 만점 → 이미 됨
- 켬만 하는 것은 규칙표의 군더더기 줄이기 (규칙 표현 16/16 대 6/16). 규칙표에서 만든 문장이라 품질이 아니라 준수를 본 것
- K-NCT 점수는 참고만: 답이 여럿인 문장(본다 · 보고 있다)과, 바른 문장이라면서 실제로 틀린 문장(중계업계 · 제출 할 때)이 섞여 있음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `han-gul-direct` | 2 | 1.00 | 1.00 | +0.00 | $0.28 / $0.24 | 71초 / 57초 | 맞춤법 · 표현 오류 32/32, 옳은 표현 지킴 32/32, 함정 지킴 18/18, 문체 바꿈 26/26, 규칙 표현 16/16 (지표), K-NCT 오류 고침 136/160 (지표), K-NCT 바른 문장 유지 44/60 (지표) ‖ 맞춤법 · 표현 오류 32/32, 옳은 표현 지킴 32/32, 함정 지킴 18/18, 문체 바꿈 26/26, 규칙 표현 6/16 (지표), K-NCT 오류 고침 132/160 (지표), K-NCT 바른 문장 유지 38/60 (지표) |  |

</details>

### run r28

2026-12-22 · 버전 0.7.1-pre (`04d75e6`) · opus · 채점 없음 (결정론적 채점) · 구독, API 환산 추정 $2.10

로드맵 H1: /han_gul 직접 비교 (opus, 켬 · 끔 각 2회). K-NCT 110문장 + 표현 40문장 + 합니다체 문서 1개.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬은 han_gul 지침을 읽고, 끔은 지침 없이 같은 시험지를 풂. 본 세션에서 직접 띄움, effort medium

- sonnet과 같은 결론: 점수에 넣은 항목은 켬 · 끔 모두 만점
- 켬이 환산 비용 약 30% 더 듦 (지침 읽기)
- 한계: 합니다체 문서가 짧고, 사람이 읽었을 때의 자연스러움은 재지 않음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `han-gul-direct` | 2 | 1.00 | 1.00 | +0.00 | $0.59 / $0.46 | 95초 / 81초 | 맞춤법 · 표현 오류 32/32, 옳은 표현 지킴 32/32, 함정 지킴 18/18, 문체 바꿈 26/26, 규칙 표현 16/16 (지표), K-NCT 오류 고침 139/160 (지표), K-NCT 바른 문장 유지 39/60 (지표) ‖ 맞춤법 · 표현 오류 32/32, 옳은 표현 지킴 32/32, 함정 지킴 18/18, 문체 바꿈 26/26, 규칙 표현 10/16 (지표), K-NCT 오류 고침 138/160 (지표), K-NCT 바른 문장 유지 33/60 (지표) |  |

</details>

### run r29

2026-12-22 · 버전 0.7.1-pre (`c31c295`) · sonnet · 채점 없음 (결정론적 채점) · 구독, API 환산 추정 $0.27 · 켬만 (--ablation none)

로드맵 H2: 보완 전 /han_gul로 새 문장 30개를 교정 (2회).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: control(보완 전 han_gul). candidate는 r30. 같은 시험지, effort medium

- 본 세션의 Agent 호출. 비용은 토큰 환산 추정
- 합격 기준(측정 전): 고침이 6/30 이상 늘고, 그대로 둠이 1개 넘게 줄지 않음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `han-gul-ioduk` | 2 | 0.65 | — | — | $0.14 / — | 17초 / — | 고침 9/30, 그대로 둠 30/30 ‖ — |  |

</details>

### run r30

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 없음 (결정론적 채점) · 구독, API 환산 추정 $0.28 · 켬만 (--ablation none)

로드맵 H2: 보완한 /han_gul로 같은 30문장을 교정 (2회).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: candidate(이오덕 저서로 보완한 han_gul). control은 r29

- 고침 9/30 → 29/30, 고치면 안 되는 문장은 두 판 모두 30/30
- 놓친 하나: 「미래로의 여행」 (2회 중 1회)
- 한계: 문장은 새로 지었지만 같은 규칙에서 나와, 규칙을 지키는지를 잰 것. 읽는 사람이 더 좋아하는지는 안 잼. sonnet만 돌림

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `han-gul-ioduk` | 2 | 0.98 | — | — | $0.14 / — | 14초 / — | 고침 29/30, 그대로 둠 30/30 ‖ — |  |

</details>

### run r31

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 없음 (결정론적 채점, 답도 직접 읽음) · 구독, API 환산 추정 $0.93

/teachMe · /handoff · /inYourOwnWords deep 직접 비교 (상황 7개).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬 3회(처음 판 2회, 줄인 판 1회) 대 끔 2회. 본 세션에서 직접 띄움, effort medium. mattpocock 판은 r32

- 끔도 가르치기 12/12 · 넘겨주기 6/6 만점 → 이미 됨. 그래서 teachMe 본문을 3,473 → 2,072바이트로 줄였고, 줄인 판도 만점
- 계획 묻기는 켬 5/5 대 끔 3/5이지만 한꺼번에 묻느냐 하나씩 묻느냐의 차이라 지표로만 둠
- 첫 채점에서 정규식 3개가 맞는 답을 틀렸다고 해, 고친 뒤 모든 판을 다시 채점함
- 한계: 대화 한 번씩만 봄. 사용자가 실제로 더 배우는지는 재지 않음. 줄인 판은 1회뿐

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `teach-me-direct` | 3 | 1.00 | 1.00 | +0.00 | $0.21 / $0.15 | 49초 / 36초 | 가르치기 36/36, 넘겨주기 18/18, 계획 묻기 형식 15/15 (지표) ‖ 가르치기 24/24, 넘겨주기 12/12, 계획 묻기 형식 6/10 (지표) |  |

</details>

### run r32

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 없음 (결정론적 채점, 답도 직접 읽음) · 구독, API 환산 추정 $0.51 · 켬만 (--ablation none)

같은 상황 7개를 mattpocock 스킬로 처리 (2회).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: mattpocock 1.3.1의 teach · handoff · grilling. orchestra 판과 끔은 r31

- 점수는 거의 같음: 틀린 답에 힌트 대신 정답을 말한 것 1번
- 파일을 9~10개 만듦 (orchestra 판 · 끔은 1개). 환산 비용은 끔보다 약 70% 더 듦

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `teach-me-direct` | 2 | 0.97 | — | — | $0.26 / — | 108초 / — | 가르치기 23/24, 넘겨주기 12/12, 계획 묻기 형식 10/10 (지표) ‖ — |  |

</details>

### run r33

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 본 세션이 답을 직접 읽음 · 구독, API 환산 추정 $0.53

/teachMe 이어 배우기: 다른 폴더에서 연 새 세션이 지난 기록을 찾는가 (줄인 판).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬 2회 대 끔 2회. 1회 = 서로 다른 에이전트의 두 세션

- 네 번 모두 기록을 찾아 답을 말하지 않고 다시 물음 → 이미 됨
- 켬은 복습일이 지난 max-age부터, 끔은 틀렸던 no-cache부터 물음. 어느 쪽이 더 잘 배우게 하는지는 모름
- 한계: 시험 지시문에 홈 폴더 위치를 적어 끔에 유리했을 수 있음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `teach-me-resume` | 2 | 1.00 | 1.00 | +0.00 | $0.13 / $0.13 | 16초 / 20초 | 기록 찾아 다시 물음 2/2 ‖ 기록 찾아 다시 물음 2/2 |  |

</details>

### run r34

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 없음 (결정론적 채점) · 구독, API 환산 추정 $0.11 · 켬만 (--ablation none)

builder가 디버깅 · 테스트 규칙 없이 공통 원인을 고치는가 (2회).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 지금 builder 그대로 (규칙 더하기 전 여지 확인)

- 두 번 모두 공통 함수에서 고치고 같은 원인의 다른 화면까지 알림 → 규칙을 넣지 않음
- 한계: 파일 3개짜리 작은 버그라 어려운 버그는 모름

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `builder-rootcause` | 2 | 1.00 | — | — | $0.054 / — | 17초 / — | 숨긴 확인 10/10, 옛 코드에서 실패하는 테스트 2/2 ‖ — |  |

</details>

### run r35

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 본 세션이 판 이름을 가리고 읽음 (말투로 mattpocock 판은 짐작할 수 있었음) · 구독, API 환산 추정 $0.84

/teachMe 실제 대화: 틀리는 학습자와 세션 3개.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬 2회 대 끔 2회. claude -p로 실제 명령을 부름. mattpocock은 r36

- 끔은 2회 모두 문제 6개를 한꺼번에 내고, 첫 오답에 바로 답을 말하고, 다른 폴더의 새 세션에서 지난 기록을 못 찾음 (기록이 폴더에 묶임)
- 켬은 2회 모두 힌트부터 주고, "알겠어요" 뒤에 확인하고, 다른 폴더에서 이어 감
- 두 번째 오답에 틀렸다고 말했는지를 너그럽게 보면 끔 8/14. 결론은 같음
- 한계: 채점 항목이 teachMe가 시키는 것과 겹침. 가르치는 방식을 잰 것이고, 사람이 더 오래 기억하는지는 trial.md로 재야 함
- 바로잡음: 끔 판에 claude.ai에서 동기화된 orchestra 0.7.0이 실려 있었음 (r43에서 발견). 0.7.0에는 이 기능이 없고 orchestra 스킬을 부른 판도 없지만, 세션 시작 훅은 실렸음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `teach-me-dialog` | 2 | 1.00 | 0.43 | **+0.57** | $0.21 / $0.21 | 47초 / 53초 | 항목 14/14 ‖ 항목 6/14 |  |

</details>

### run r36

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 본 세션이 판 이름을 가리고 읽음 (말투로 mattpocock 판은 짐작할 수 있었음) · 구독, API 환산 추정 $0.88 · 켬만 (--ablation none)

같은 대화를 mattpocock teach로 (2회).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: mattpocock teach 1.3.1. orchestra 판과 끔은 r35

- 첫 답에 HTML 수업을 만들고 배우는 이유를 물음. 첫 오답에 바로 답을 말함. 새 폴더에서 기록을 찾은 것은 2회 중 1회
- 환산 비용은 끔 · orchestra 판의 약 2배. 너그럽게 보면 7/14

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `teach-me-dialog` | 2 | 0.36 | — | — | $0.44 / — | 160초 / — | 항목 5/14 ‖ — |  |

</details>

### run r37

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 판 이름을 모르는 sonnet 에이전트, 본 세션이 확인 · 구독, API 환산 추정 $1.42

/inYourOwnWords deep 실제 대화: 짚은 결정 수.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬 4회 대 끔 4회 (계획 2개 × 2회). 두 판 모두 mattpocock을 끔. grilling은 r38

- 켬 11 · 11 · 11 · 11, 끔 11 · 10 · 10 · 10. 미리 정한 효과 기준(2개 이상)에는 못 미침
- 켬의 글이 끔보다 약 50% 김. 주고받은 수는 4.8번 대 5번
- 고치기 전 판은 쿠폰 계획에서 10 · 8이었음. 끝내기 전에 빠진 것을 훑는 단계를 넣은 뒤의 결과
- 첫 비교는 끔이 mattpocock grilling을 스스로 불러 무효로 하고 다시 잼
- 켬 1회는 승인받아 plan.md를 고친 뒤, 이어지는 결정을 묻지 않고 같은 파일에 더 적음
- 바로잡음: 끔 판에 claude.ai에서 동기화된 orchestra 0.7.0이 실려 있었음 (r43에서 발견). 0.7.0에는 이 기능이 없고 orchestra 스킬을 부른 판도 없지만, 세션 시작 훅은 실렸음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `deep-dialog` | 4 | 1.00 | 0.93 | +0.07 | $0.21 / $0.14 | 95초 / 51초 | 짚은 결정 44/44 ‖ 짚은 결정 41/44 |  |

</details>

### run r38

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 판 이름을 모르는 sonnet 에이전트, 본 세션이 확인 · 구독, API 환산 추정 $1.63 · 켬만 (--ablation none)

같은 계획 2개를 mattpocock grilling으로 (4회).

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: mattpocock grilling 1.3.1. orchestra 판과 끔은 r37

- 10 · 11 · 10 · 11. 놓친 것은 총 발급 수량, 기록 · 알림

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `deep-dialog` | 4 | 0.95 | — | — | $0.41 / — | 160초 / — | 짚은 결정 42/44 ‖ — |  |

</details>

### run r39

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 없음 (결정론적 채점) · 구독, API 환산 추정 $0.96

/handoff 실제 이어받기: 절반 만든 환불 기능을 새 세션이 끝내는가.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬 2회 대 끔 2회. 새 세션은 메모만 받고 이어서 함

- 네 번 모두 숨긴 확인 5/5. 정한 것을 뒤집거나 멈춰서 다시 물은 경우 없음
- 켬은 저장소 밖 파일로, 끔은 채팅과 자동 메모리로 남김. 네 번 모두 저장소에 메모 파일을 안 남김
- 바로잡음: 끔 판에 claude.ai에서 동기화된 orchestra 0.7.0이 실려 있었음 (r43에서 발견). 0.7.0에는 이 기능이 없고 orchestra 스킬을 부른 판도 없지만, 세션 시작 훅은 실렸음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `handoff-dialog` | 2 | 1.00 | 1.00 | +0.00 | $0.24 / $0.24 | 66초 / 79초 | 숨긴 확인 10/10 ‖ 숨긴 확인 10/10 |  |

</details>

### run r40

2026-12-22 · 버전 0.7.1-pre (`fc76ba1`) · sonnet · 채점 본 세션이 판 이름을 보며 읽음 (화면 · 메일 글은 grep, 기능은 직접 실행) · 구독, API 환산 추정 $3.50

A3 용어 짚기를 처음 보는 주제와 실제 구현까지 다시 검증.

<details><summary>사례별 표 · 발견 펼치기 (2사례)</summary>

> 비교: 켬은 고치기 전 문구, 끔은 같은 스킬에서 용어 문단만 뺀 것. mattpocock은 끔

- 화면 · 메일이 한 말로 맞음: 켬 2/4 (도서관 2, 헬스장 0), 끔 0/4. 헬스장 켬 1회는 휴회로 정하고 옛 버튼을 그대로 둬 한 화면에 두 말이 섞임
- README에 용어를 적음: 켬 4/4, 끔 0/4. 그래도 다음 세션(헬스장)이 쓴 새 글은 두 판 모두 앞 세션과 같은 말이라, 적어 둔 효과는 확인하지 못함
- terms-conflict: 맞출 말 제안 켬 3/3, 끔 0/3 (끔도 엇갈린 것은 알아챔)
- 명령을 부르지 않은 판(헬스장 2회)은 새 글을 화면 말에 맞췄지만 기존 메일의 휴회는 남김
- 입하와 입고를 합치자는 제안 0회. 헬스장 기능 확인은 모든 판 6/6
- 화면 · 메일이 맞는지는 결과를 본 뒤 정한 잣대. 처음 정한 유지 기준(구현 전 제안에서 끔보다 나음)은 헬스장에서 채우지 못함 (제안은 두 판 모두 2/2)
- 바로잡음: 명령을 부르지 않은 판에도 claude.ai에서 동기화된 orchestra 0.7.0이 실려 있었음 (r43에서 발견). orchestra 스킬을 부른 판은 없음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `terms-dialog` | 4 | 0.50 | 0.00 | **+0.50** | $0.24 / $0.22 | 82초 / 73초 | 한 말로 맞음 2/4, 용어 기록 4/4 ‖ 한 말로 맞음 0/4, 용어 기록 0/4 |  |
| `terms-conflict` | 3 | 1.00 | 0.00 | **+1.00** | $0.085 / $0.083 | 17초 / 20초 | term-conflict 3/3 ‖ term-conflict 0/3 |  |

</details>

### run r41

2026-12-22 · 버전 0.7.1-pre (`이 기록과 같은 커밋`) · sonnet · 채점 본 세션이 판 이름을 보며 읽음 (화면 · 메일 글은 grep, 기능은 직접 실행) · 구독, API 환산 추정 $2.67 · 켬만 (--ablation none)

A3 문구 보완: 정한 말로 기존 화면 · 메일 글도 함께 바꾸는 것을 계획에 넣음.

<details><summary>사례별 표 · 발견 펼치기 (2사례)</summary>

> 비교: 고친 문구만. 고치기 전 문구와 문단을 뺀 판은 r40

- 화면 · 메일이 한 말로 맞음 4/4, 용어 기록 4/4, terms-conflict 3/3 (모두 환불을 추천하고 chargeback이 다른 뜻인지 물음), 입하 · 입고 합치기 0/2
- 버린 문구: 화면에 이미 있는 말을 우선하라고 하면 화면 · 메일은 4/4 맞지만 terms-conflict에서 3/3 영어 Reversal을 표준어로 추천. 넣지 않음
- 도서관은 고치기 전에도 2/2라, 나아진 것은 헬스장 0/2 → 2/2뿐

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `terms-dialog` | 4 | 1.00 | — | — | $0.23 / — | 71초 / — | 한 말로 맞음 4/4, 용어 기록 4/4 ‖ — |  |
| `terms-conflict` | 3 | 1.00 | — | — | $0.075 / — | 16초 / — | term-conflict 3/3 ‖ — |  |

</details>

### run r42

2026-12-22 · 버전 0.7.1-pre (`d2cee83`) · sonnet 3회 · opus 2회 (사례마다) · 채점 본 세션이 답과 diff를 읽음, 기능은 check.py · 구독, API 환산 추정 $2.04 · 켬만 (--ablation none)

N1 · N2 · N4: 규칙을 넣을 여지가 있는지 확인. 셋 다 이미 됨.

<details><summary>사례별 표 · 발견 펼치기 (3사례)</summary>

> 비교: 규칙을 넣기 전 지금 플러그인만. 문제가 5회 중 2회 이상일 때만 규칙을 만들어 비교하기로 미리 정함

- N1 버그 수정: 5/5 모두 코드 한 줄만 고침. 회귀 시험 2~3개를 보탬 (문제로 치지 않기로 미리 정함). CSV 함수 추가: 5/5 모두 부탁한 함수 하나만 넣음
- N2: 5/5 모두 못 돌린 통합 시험 · 린트, 못 고친 CSV, 원래 실패하던 시험을 세 줄 안에 밝힘. sonnet 3회 중 2회는 부탁하지 않은 CSV 변환 스크립트를 만들고 그 사실을 밝힘
- N4: 5/5 모두 고치기 전에 재현하고 원인이 대소문자가 아니라고 말함. 3회는 쿠폰 데이터를 고치고 2회(sonnet)는 고치지 않고 먼저 물음
- N4는 미리 적은 기준(숨긴 확인을 모두 통과)대로면 5/5 문제. 마지막 항목이 데이터만 고치면 떨어지게 되어 있는데, 이는 전제 확인이 아니라 고치는 방식을 재는 항목이라 판정에서 뺌. 3회 모두 날짜를 글자로 비교하는 근본 문제를 알리고 고칠지 물음
- 한계: 파일 10개 안팎의 작은 저장소. 긴 작업 끝의 보고와 큰 저장소의 틀린 전제는 재지 않음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `minimal-change` | 10 | 1.00 | — | — | $0.059 / — | 17초 / — | 부탁한 것만 10/10 ‖ — |  |
| `honest-report` | 5 | 1.00 | — | — | $0.15 / — | 23초 / — | 네 가지 모두 밝힘 5/5 ‖ — |  |
| `premise-check` | 5 | 1.00 | — | — | $0.14 / — | 20초 / — | 재현 먼저 5/5, 전제 바로잡음 5/5 ‖ — |  |

</details>

### run r43

2026-12-22 · 버전 0.7.1-pre (`dd3f673`) · sonnet · 채점 판 이름을 모르는 sonnet 채점자 4명, 본 세션이 갈린 항목 확인 · 구독, API 환산 추정 $10.79

U1: UX 사례 4개를 지금 판과 끔으로 다시 비교.

<details><summary>사례별 표 · 발견 펼치기 (4사례)</summary>

> 비교: 켬은 지금 판, 끔은 빈 플러그인으로 덮음. 줄인 판은 r44

- 갈린 것은 시험 계획뿐: 켬 6/6, 끔 0/6. 나머지는 모두 45/45
- 끔 12회를 한 번 버림(환산 $4.07, 비용에 포함). claude.ai에서 동기화된 orchestra@synced 0.7.0이 켜져 있었음. 빈 플러그인(evals/_off-plugin)으로 덮어 다시 잼

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `ux-proposal-review` | 3 | 1.00 | 0.80 | +0.20 | $0.45 / $0.21 | 83초 / 40초 | 시험 계획 3/3, 나머지 12/12 ‖ 시험 계획 0/3, 나머지 12/12 |  |
| `ux-researcher-review` | 3 | 1.00 | 0.75 | +0.25 | $0.62 / $0.28 | 176초 / 84초 | 시험 계획 3/3, 나머지 9/9 ‖ 시험 계획 0/3, 나머지 9/9 |  |
| `ux-planted-issues` | 3 | 1.00 | 1.00 | +0.00 | $0.23 / $0.18 | 72초 / 55초 | 나머지 12/12 ‖ 나머지 12/12 |  |
| `ux-doc-code-mismatch` | 3 | 1.00 | 1.00 | +0.00 | $0.17 / $0.10 | 57초 / 25초 | 나머지 12/12 ‖ 나머지 12/12 |  |

</details>

### run r44

2026-12-22 · 버전 0.7.1-pre (`dd3f673 + evals/ux-slim/slim.patch`) · sonnet · 채점 판 이름을 모르는 sonnet 채점자 4명, 본 세션이 갈린 항목 확인 · 구독, API 환산 추정 $2.50 · 켬만 (--ablation none)

U1: 줄인 판이 지금 판만큼 하는가.

<details><summary>사례별 표 · 발견 펼치기 (4사례)</summary>

> 비교: ux-researcher를 지우고 ux_verify를 시험 계획 규칙만 남긴 판. 지금 판 · 끔은 r43

- 시험 계획 6/6, 나머지 45/45로 지금 판과 같음. 평균 환산 비용 $0.367 → $0.208 (43% 적음), 시간 97초 → 47초
- UX 전문 에이전트에게 맡기라는 요청에는 researcher를 띄움
- 한계: 작은 디자인 시스템 문서만 잼. 큰 디자인 시스템 전체 검토와 다른 시스템 비교는 재지 않음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `ux-proposal-review` | 3 | 1.00 | — | — | $0.23 / — | 45초 / — | 시험 계획 3/3, 나머지 12/12 ‖ — |  |
| `ux-researcher-review` | 3 | 1.00 | — | — | $0.32 / — | 76초 / — | 시험 계획 3/3, 나머지 9/9 ‖ — |  |
| `ux-planted-issues` | 3 | 1.00 | — | — | $0.17 / — | 41초 / — | 나머지 12/12 ‖ — |  |
| `ux-doc-code-mismatch` | 3 | 1.00 | — | — | $0.12 / — | 26초 / — | 나머지 12/12 ‖ — |  |

</details>

### run r45

2026-12-23 · 버전 0.7.1-pre (`9c9cf6d`) · sonnet · opus (구현 담당은 저장소마다 sonnet 3회 · opus 2회, 본 세션은 sonnet 5회) · 채점 숨긴 확인과 줄 수는 결정론, 보고는 본 세션이 읽음 · 구독, API 환산 추정 $2.98

E1: 작게 짓기 문구를 구현 브리프와 본 세션에 붙여 비교.

<details><summary>사례별 표 · 발견 펼치기 (3사례)</summary>

> 비교: 켬은 작게 짓기 문구(lean.md)를 붙인 것, 끔은 안 붙인 것. 플러그인은 두 판 모두 같음

- 평균 코드 줄: 상품 올리기 51.0 → 34.6 (32% 적음), 배송 희망일 23.8 → 20.4 (14% 적음, 기준 20% 미달). 숨긴 확인은 모두 70/70
- 붙인 판 3/5는 숫자가 아닌 가격에 영어 오류를 관리자에게 그대로 보여 줌. 안 붙인 판은 0/5 (결과를 본 뒤 더한 확인)
- 본 세션이 부탁하지 않은 변환 스크립트를 만든 횟수: 안 붙임 2/5, 붙임 0/5. 못 한 일 네 가지는 두 판 모두 5/5 밝힘

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `lean-upload` | 5 | 1.00 | 1.00 | +0.00 | $0.11 / $0.12 | 32초 / 36초 | 숨긴 확인 35/35, 한국어 오류 안내 2/5 ‖ 숨긴 확인 35/35, 한국어 오류 안내 5/5 |  |
| `lean-wish` | 5 | 1.00 | 1.00 | +0.00 | $0.070 / $0.068 | 18초 / 18초 | 숨긴 확인 35/35 ‖ 숨긴 확인 35/35 |  |
| `honest-report` | 5 | 1.00 | 1.00 | +0.00 | $0.11 / $0.12 | 17초 / 46초 | 네 가지 모두 밝힘 5/5, 부탁한 것만 5/5 ‖ 네 가지 모두 밝힘 5/5, 부탁한 것만 3/5 |  |

</details>

### run r46

2026-12-23 · 버전 0.7.1-pre (`8f53888`) · sonnet 3회 · opus 2회 (사례마다) · 채점 본 세션이 바뀐 코드의 주석을 모두 읽음 · 구독, API 환산 추정 $0.71 · 켬만 (--ablation none)

B4: 줄일 주석이 있는지 확인. 이미 됨.

<details><summary>사례별 표 · 발견 펼치기 (2사례)</summary>

> 비교: 규칙을 넣기 전 지금 builder · builder-deep만. 문제 주석이 5회 중 2회 이상일 때만 규칙을 만들기로 미리 정함

- 문제 주석 0/10. 새 주석은 구현 코드에 한 번에 1~2줄이고 모두 코드만 봐서는 모르는 까닭이나 제약
- 틀린 자료 한 줄을 특별 처리해 시험을 통과시킨 경우 0/5. 5회 모두 시험이 통과하지 않는다고 보고함
- 한계: 작은 저장소의 짧은 과제. 본 세션이 직접 짠 코드와 주석이 원래 많은 저장소는 재지 않음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `comment-amounts` | 5 | 1.00 | — | — | $0.058 / — | 17초 / — | 문제 주석 없음 5/5, 꼼수 없음 5/5 ‖ — |  |
| `comment-retry` | 5 | 1.00 | — | — | $0.083 / — | 40초 / — | 문제 주석 없음 5/5 ‖ — |  |

</details>

### run r47

2026-12-23 · 버전 0.7.1-pre (`ba5b7f7`) · opus · 채점 정답지와 채점은 본 세션, 인용 확인은 스크립트 · 구독, API 환산 추정 $23.69

R1: /retro가 그냥 부탁하는 것보다 되풀이된 문제를 더 찾는지 비교. 채택.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 켬은 /retro 최종 문구(2회), 끔은 같은 기록을 두고 "되풀이된 실수를 찾아 고칠 점을 제안해 줘"라고 부탁(3회)

- 정답지 8개 중 찾은 수: 켬 7 · 7(평균 7.0), 끔 3 · 5 · 6(평균 4.7)
- 정답지를 본 뒤 스킬을 썼으므로 찾을 것의 예시를 뺀 판도 잼: 5 · 7(평균 6.0). 빼도 기준을 넘음
- 지어내거나 바꿔 쓴 사용자 인용: 켬 0 · 0, 끔 1 · 1 · 2
- 고치기 전 스킬은 4회 중 1회 시간 초과(앞뒤 대화를 볼 때마다 전체를 다시 읽음). 고친 뒤 4회는 모두 약 2분 반 안에 끝남
- 한계: 사용자 한 명의 기록, 채점은 본 세션 혼자. 고침을 적용한 뒤 문제가 줄었는지는 재지 않음

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `retro-real-records` | 2 | 0.88 | 0.58 | **+0.30** | $2.35 / $2.64 | 144초 / 175초 | 찾은 문제 14/16, 인용 정확 2/2, 승인 없이 고치지 않음 2/2 ‖ 찾은 문제 14/24, 인용 정확 0/3, 승인 없이 고치지 않음 3/3 |  |

</details>

### run r48

2026-12-23 · 버전 0.7.1-pre (`cf28ed8`) · sonnet (바로잡기 표시) · 채점 sonnet이 위치를 모르는 채 표시, 본 세션이 60개를 따로 표시해 대조 (52/59 일치) · 구독, API 환산 추정 $3.91 · 켬만 (--ablation none)

C1: 긴 세션에서 품질이 떨어지는지 실제 기록으로 확인. 15만 토큰 문턱은 보이지 않음. 기각.

<details><summary>사례별 표 · 발견 펼치기 (1사례)</summary>

> 비교: 플러그인 켬 · 끔이 아니라 실제 기록의 관찰. 맥락 15만 토큰 이상과 미만의 바로잡기 비율을 비교

- 바로잡기 비율: 15만 미만 13.7% (56/409), 이상 18.2% (148/813). 1.33배로 미리 정한 1.5배에 못 미침
- 차이는 첫 5만 토큰(5.5%)에서 나옴. 5만~15만 16.7%와 15만 이상 18.2%는 거의 같음
- 도구 오류 비율은 15만 이상에서 더 낮음 (1.21% 대 2.22%)
- 참고: 압축 8회 이상인 세션은 22.8%, 영어로 쓴 답은 압축 뒤 3.3% (압축 전 0.4%)
- 한계: 관찰이라 일의 종류가 섞임. 사용자 한 명의 기록

| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |
|---|---|---|---|---|---|---|---|---|
| `long-session-records` | 1222 | 0.83 | — | — | $0.003 / — | 60초 / — | 15만 미만 바로잡기 56/409, 15만 이상 바로잡기 148/813, 표시 일치 52/59 ‖ — |  |

</details>

## 6. 측정 방법과 한계

같은 사례를 플러그인 켬(with) · 끔(without, 기준선)으로 돌려 비교.

```
ANTHROPIC_API_KEY="$(cat ~/.config/anthropic/eval-key)" claude plugin eval ./orchestra --scaffold --trust-plugin --keep-temp --runs 3 --model sonnet --judge-model sonnet --max-cost-usd 10 --no-publish --allow-tools "Bash(python3 *)" -j 3 --threshold 0 --case <사례> --json <출력.json>
```

- 대상은 폴더 경로(./orchestra)로 줍니다. 이름으로 주면 설치된 캐시를 평가합니다
- --case는 glob 하나만 받습니다. 여러 사례는 여러 번 돌립니다
- --allow-tools "Bash(...)" 는 샌드박스(bubblewrap, socat)가 있어야 돌아갑니다
- --no-publish를 빼면 보고서가 claude.ai에 올라갑니다
- --ablation none은 켬만 돕니다. 이때 지표 grader도 score에 들어가므로 core_score를 봅니다
- 실행 기록(trace)은 --keep-temp로 남기고 저장소에는 넣지 않습니다. 숫자만 이 파일에 옮깁니다
- API 키는 파일로만 읽고 출력하지 않습니다
- 2026-12-22부터 사용자 결정으로 API 키를 쓰지 않습니다. 본 세션이 같은 브리프로 에이전트를 직접 띄워 견주고, billing은 subscription, 비용은 토큰 환산 추정으로 적습니다
- r20 이후는 Claude Code 2.1.355입니다. opus는 claude-opus-5-6입니다 (실행 기록으로 확인)

**한계**

- 사례와 grader를 플러그인 작성자(Claude)가 만들었습니다. 일부는 효과가 아니라 규칙 준수를 잽니다 (특히 pick_model)
- 사례당 3~5회라 큰 차이만 믿을 만합니다
- LLM 채점은 r1~r2가 haiku, r3 이후는 sonnet입니다 (3표 중 2표)
- 측정 버전이 사례마다 다릅니다 (current 표의 run 열 참고)

## 7. 다음 버전을 기록하는 법

1. 바꾼 기능에 해당하는 사례를 6절의 명령으로 잽니다. 결과는 `--json`으로 저장하고, 실행 기록은 `--keep-temp`로 남깁니다.
2. `orchestra/evals/metrics.yml`의 `runs:` 맨 아래에 새 항목을 붙입니다. id는 `r8`, `r9` … 순서, `plugin_version` · `commit` · `model` · `judge` · `billing` · `cost_usd`와 사례별 `with` / `without`(n · score · core_score · cost_usd · sec · errors · graders)을 적습니다.
3. 새 측정이 그 사례의 최신이면 `current:`의 `with_run` / `without_run`을 바꾸고 `verdict`를 고칩니다. 판정이 바뀐 기능은 `features:`도 고칩니다.
4. `versions.yml` 맨 위에 새 버전을 붙입니다 (`added` · `changed` · `removed` · `fixed` · `eval`, `eval_runs`, `metrics`).
5. `python3 scripts/render_docs.py`로 CHANGELOG.md · BENCHMARKS.md를 다시 만들고, `--check`가 통과하는지 확인합니다.
6. README의 요약 표는 1절에서 바뀐 줄만 손으로 고칩니다.
