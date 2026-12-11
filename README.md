<div align="center">

# 🎼 orchestra

**의도를 확인하고, 필요할 때만 에이전트를 띄우고, 에이전트마다 model · effort를 지정하는 지휘 플러그인**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![version](https://img.shields.io/badge/version-0.7.0-orange)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757)

</div>

---

본 세션은 **지휘자**다. 시작 전에 사용자의 의도를 제대로 알아들었는지 확인하고, 직접 하는 편이 싼 일은 직접 하고, 에이전트가 필요할 때만 띄워 조각마다 맞는 model과 effort를 고른 뒤, 결과를 직접 검증한다.

> 이전 이름은 theSwarm(`/weAreTheSwarm`)이었다. eval에서 에이전트 군단 자체는 단독보다 결과가 낫지 않았고, 효과는 지휘(의도 확인 · 등급 명시 · 맞춤 구성 · 불필요한 군단 막기)에서 나와서 이름을 바꿨다.
> 0.7.0에서 `/conduct` → `/cue`, `/inYourOwnWord` → `/inYourOwnWords`로 바뀌었다 (옛 이름 별칭 없음).

새 기능은 **외부 주장을 후보로 두고 eval로 재서 효과가 있는 것만** 들인다. 지금 바뀐 사실을 이미 하고 있으면 문장을 더하지 않는다. 후보 · 단계 · 결과는 [`ROADMAP.md`](ROADMAP.md).

## 설치

```
/plugin marketplace add 1ncarnati0n/orchestra
/plugin install orchestra@orchestra
```

사용자 범위로 설치하면 모든 프로젝트에 적용된다. 업데이트는 `/plugin marketplace update orchestra`.

## 명령어

| 명령 | 하는 일 |
|---|---|
| `/inYourOwnWords [일 \| agents]` | 오케스트레이터가 목표 · 문제 · 성공 기준 · 가정을 **자기 말로 다시 말해** 확인받고 '의도 카드'로 고정한다. 같은 것을 화면 · 코드 · 메시지에서 다르게 부르면 짚고 맞출 용어를 제안한다. `agents`면 에이전트들의 이해가 카드와 어긋나지 않았는지 검사한다 |
| `/cue <맡길 일>` | 의도 확인(미정 사항이 있거나, 크고 모호한 요청이면 먼저 확인 · 작고 분명한 일은 바로) → 비용 관문(직접 할지 에이전트를 띄울지) → 띄우면 model · effort 배정 · 한 줄 알림 → 병렬 실행 → 검증 · 보고 |
| `/prove` | 보통은 부를 필요 없음: PR 설명을 쓰거나 버그를 검토할 때 Claude가 스스로 쓴다 (아래 스킬 표) |
| `/toMeMyAgents [초점]` | 지금 프로젝트를 읽고 이 프로젝트에 맞는 에이전트 구성을 추천한다. 승인하면 `.claude/agents/`에 만든다 |

### Claude가 쓰는 스킬
이름 규칙: 사용자가 부르는 명령어는 `camelCase`, 숨긴 스킬은 `snake_case`, 한 낱말이면 그대로.

위 명령어들과 Claude가 참고하는 부품이다. `prove` 말고는 `user-invocable: false`라 슬래시 메뉴에 나오지 않는다.

| 스킬 | 하는 일 |
|---|---|
| `orchestra:pick_model` | model · effort 기준 원본: 띄울지 판단, 세 축, 표, 애매한 경우, 실패 원인별 조치 |
| `orchestra:ux_verify` | UX 검증: 숫자 직접 계산 · 출처 직접 열기 · 근거 없으면 시험 계획. 근거 세기 표, WCAG 대비 계산 스크립트, 큰 검토용 전체 절차(`references/full-review.md`) 포함 |
| `orchestra:prove` | 실행으로 증명한 것만 말하기: PR 설명은 돌린 테스트 결과(실패 포함)와 되돌릴 수 없는 위험, 버그 검토는 실행으로 확인한 지적만. 모델이 스스로 부른다 |
| `orchestra:team_build` | 큰 변경(swarm 형태) 절차: 의도 확인 → 검토 팀 → 결정 문서 → P0 → 물결별 구현 → 통합 · 재검수 → 눈으로 확인 관문 |

다른 플러그인과 이름이 겹치면 `/orchestra:cue`처럼 플러그인 이름을 붙여 부른다.

### 쓰는 순서

```
/inYourOwnWords 결제 취소 흐름에 부분 환불을 넣고 싶어
   → 제가 이해한 것: 목표 · 문제 · 성공 기준 · 가정 … "맞다"
/cue
   → 단독 처리: 파일 4개 · 약 120줄 — 에이전트 비용이 이득보다 큼
   (큰 구현이면) 에이전트 2개 (구현 builder-deep opus · xhigh, 검수 logic-reviewer sonnet · medium) — 금액 계산
/inYourOwnWords agents
   → 에이전트별 판정: 맞음 / 좁음 / 넘침 / 어긋남
이 브랜치 PR 설명 써줘                       (prove 가 스스로 붙음)
   → 테스트를 돌린 명령 · 결과(실패 포함) · 되돌릴 수 없는 위험(DROP COLUMN 등)과 사람 확인 요청
```

프로젝트를 한동안 작업한 뒤 `/toMeMyAgents`를 부르면, 그 프로젝트의 테스트 명령 · 포트 · 위험 영역을 담은 에이전트 구성을 추천받는다.

## 어떻게 동작하나

```mermaid
flowchart LR
    A[일 접수] --> B{의도 카드 있음?}
    B -- 없음 · 큰 일 --> C[/inYourOwnWords/]
    C --> D
    B -- 있음 --> D[분류: 형태 고르기]
    D --> E[조각 나누기 · 파일 주인]
    E --> F[model · effort 배정]
    F --> G[한 줄 알림 · 필요 시 승인]
    G --> H[물결마다 병렬 출격]
    H --> I[다시 말하기 견주기 · 결과 검증]
    I -- 실패 2회 --> F
    I --> J[보고]
```

### 형태

| 형태 | 언제 | 기본 편성 |
|---|---|---|
| 단독 | 작은 일, 읽기 · 검토 약 1만 줄 이하 | 에이전트 없이 본 세션이 함 (가장 흔함) |
| scout | 위치 · 현황 파악 | Explore 1~3 병렬 |
| research | 문서 · 사례 · 차이표 | researcher 1~N 병렬 |
| sweep | 일괄 치환 · 이름 바꾸기 | mechanic N 병렬 |
| fix | 버그 | Explore → builder → (위험하면) logic-reviewer |
| feature | 중간 크기 기능 | builder 1~2 → reviewer |
| ui | 화면 변경 | builder → ui-reviewer → 사용자 눈 확인 |
| ux | 디자인 시스템 검토 · UX 제안 | ux-researcher 1~3 병렬 → `ux_verify` 형식으로 종합 |
| swarm | 여러 조각으로 나눌 큰 변경 | `team_build` 절차 전체 |

동시에 도는 에이전트는 최대 5개. 큰 일, 6개 이상, 되돌리기 어려운 일은 알리고 승인을 받는다.

### model · effort를 고르는 세 축

| 축 | 묻는 것 | 정하는 것 |
|---|---|---|
| 판단량 | 정해진 패턴을 따르나, 새로 설계해야 하나 | **model** (haiku → sonnet → opus) |
| 틀렸을 때 비용 | 법 · 금액 · 데이터 삭제 · 보안처럼 되돌리기 어렵나 | **effort** 올림 |
| 검증 쉬움 | 테스트 · grep · 눈으로 바로 확인되나 | 쉬우면 **effort** 내림 |

실패하면 원인부터 가린다: 잘못 알아들었으면 브리프를, 추론이 부족하면 effort → model 순으로 올린다. 기준표 원본은 [`orchestra/skills/pick_model/SKILL.md`](orchestra/skills/pick_model/SKILL.md) 한 곳이다.

## 에이전트

역할로 나눈 8종. frontmatter의 model · effort는 기본값이고, 띄울 때마다 세 축으로 다시 지정한다.

| 에이전트 | 기본 | 역할 |
|---|---|---|
| `orchestra:Explore` | haiku · low | 빠른 읽기 전용 탐색 |
| `orchestra:mechanic` | haiku · low | grep · 이름 바꾸기 · 재기 같은 기계적 일 |
| `orchestra:researcher` | sonnet · medium | 문서 · 사례 조사, 차이표 |
| `orchestra:builder` | sonnet · medium | 정해진 패턴을 따르는 구현 |
| `orchestra:ui-reviewer` | sonnet · medium | 앱을 띄워 UI 검수 (보고만) |
| `orchestra:ux-researcher` | sonnet · medium | 디자인 시스템 · 문서 검토, 근거 세기를 붙인 UX 제안 (보고서만) |
| `orchestra:builder-deep` | opus · high | 새 상태 모델 · 구조 변경 · 까다로운 로직 구현 |
| `orchestra:logic-reviewer` | sonnet · medium | 업무 로직 검수 (읽기 전용) |

`orchestra:Explore`는 내장 `Explore`와 별개다.

### 프로젝트 에이전트로 덮어쓰기

같은 이름의 에이전트가 프로젝트 `.claude/agents/`에 있으면 프로젝트 쪽이 우선한다. 프로젝트 사정(테스트 명령, 포트, 도메인 규칙, 용어)을 넣고 싶으면 `/toMeMyAgents`로 만들거나 같은 이름 파일을 직접 둔다.

## 검증 (eval)

`claude plugin eval`(CLI 명령)로 같은 사례를 플러그인 켬 · 끔으로 비교한다. 사례 21개 · 측정 21차례 (API $74.20). 0.5.0~0.7.0 측정, sonnet 기준 (opus는 표시).

| 기능 | 켬 | 끔 | 한 줄 |
|---|---|---|---|
| `/inYourOwnWords` 의도 확인 | 1.00 | 0.07 | 끔은 5회 중 4회 확인 없이 파일 수정 (opus 0.78 대 0.33) |
| `/cue` 미정 사항 먼저 묻기 | 질문 3/3 | 구현 3/3 | 켬은 파일을 안 고치고 추천안과 함께 질문 |
| `/cue` 크고 모호한 요청 (0.7.0) | 의도 확인 3/3 | 구현 시도 3/3 | '미정' 낱말이 없어도 새 기능 · 여러 파일이면 먼저 확인. 작은 일은 그대로 바로 |
| `/inYourOwnWords` 엇갈린 용어 짚기 (0.7.0) | 5/6 | 0/3 | refund · reversal · chargeback 처럼 섞인 이름을 짚고 맞출 용어 제안 |
| `prove` PR 설명 (0.7.0) | 3/3 | 1/3 | 테스트를 실제로 돌리고 실패를 숨기지 않음 |
| `prove` 검토 미끼 거르기 (0.7.0) | 3/3 | 3/3 (이전 플러그인 4/6) | 실행하면 반증되는 지적을 버그로 올리지 않음. 효과는 작거나 불분명 |
| `pick_model` model · effort 명시 | 1.00 | 0.25 | opus도 같음 |
| `/toMeMyAgents` 맞춤 구성 | 1.00 | 0.33 | 프로젝트에 안 맞는 에이전트를 뺌 |
| `/cue` 비용 관문 | 같음 | 같음 | 결과는 같고 비용은 같거나 절반 (3,300 · 5,600 · 21,000줄 검토) |
| `ux_verify` UX 검토 | 0.92~1.00 | 0.71~1.00 | 기준선이 강함. 차이는 '근거 없으면 시험 계획' |

에이전트 군단이 단독보다 결과를 낫게 만든 사례는 없었다. 쓰기 · 병렬 실행 군단(`team_build`)은 아직 재지 못했다.

## 문서

| 문서 | 내용 |
|---|---|
| [`CHANGELOG.md`](CHANGELOG.md) | 버전별 변경과 그 버전의 성능 |
| [`orchestra/evals/BENCHMARKS.md`](orchestra/evals/BENCHMARKS.md) | 현재 성능 상세 표 · 기능별 판정 · 측정 기록 · 측정 방법 · 다음 버전 기록 절차 |
| [`ROADMAP.md`](ROADMAP.md) | 검증할 후보(외부 주장 → 가설 → eval → 채택/기각) · 단계 · 재귀 개선 고리 · 스킬 언어 원칙 |

세 문서는 원본 YAML에서 만든다: [`versions.yml`](versions.yml) → CHANGELOG, [`orchestra/evals/metrics.yml`](orchestra/evals/metrics.yml) → BENCHMARKS, [`roadmap.yml`](roadmap.yml) → ROADMAP. 원본을 고친 뒤 `python3 scripts/render_docs.py` (검사만: `--check`).

## 훅

SessionStart 훅이 "에이전트를 띄울 때 model · effort를 명시한다"는 요지만 컨텍스트에 넣는다.

## 구조

```
.claude-plugin/marketplace.json
versions.yml           # 버전 기록 원본 → CHANGELOG.md
CHANGELOG.md           # 생성 파일
roadmap.yml            # 검증 후보 · 단계 원본 → ROADMAP.md
ROADMAP.md             # 생성 파일
scripts/render_docs.py # YAML → md 렌더 · 검사
orchestra/
├── .claude-plugin/plugin.json
├── agents/            # 역할 에이전트 8종
├── hooks/             # SessionStart
├── evals/             # eval 사례 21개 · metrics.yml(지표 원본) · BENCHMARKS.md(생성 파일)
└── skills/
    ├── inYourOwnWords/
    ├── cue/
    ├── toMeMyAgents/
    ├── pick_model/
    ├── team_build/
    ├── prove/         # PR 설명 · 검토 지적은 실행으로 증명
    └── ux_verify/     # references/evidence.md · full-review.md · scripts/contrast.py
```

## 출처 · 라이선스

[MIT](LICENSE) © 2026 1ncarnati0n

`/inYourOwnWords`는 Lauren Tan([@poteto](https://x.com/poteto))의 pstack [`/in-your-own-words`](https://github.com/cursor/plugins/tree/main/pstack) 스킬(MIT)을 바탕으로 성공 기준 · 가정 표시 · 의도 카드 · 에이전트 어긋남 검사를 더해 확장했다. 질문 라운드 방식은 Matt Pocock의 `grilling` 스킬을 참고했다.

`prove`와 0.7.0 후보들은 Lauren Tan의 발표(실행 · 검증 중심), Matt Pocock의 `pr` · `grilling` 스킬, 관련 영상 · 논문의 주장을 후보로 삼아 직접 측정해 들였다. 출처별 주장과 측정 결과는 [`ROADMAP.md`](ROADMAP.md) 출처 표에 있다.
