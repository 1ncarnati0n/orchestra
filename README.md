<div align="center">

# 🎼 orchestra

**의도를 확인하고, 필요할 때만 에이전트를 띄우고, 에이전트마다 model · effort를 지정하는 지휘 플러그인**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![version](https://img.shields.io/badge/version-0.7.1-orange)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757)
![Codex plugin](https://img.shields.io/badge/Codex-plugin-10a37f)

[설치](#설치) · [빠른 시작](#빠른-시작) · [명령어](#명령어) · [동작 방식](#동작-방식) · [검증 결과](#검증-결과) · [로드맵](#개선-방식과-로드맵) · [문서 지도](#문서-지도)

</div>

---

orchestra는 Claude Code와 Codex의 본 세션을 **지휘자**로 만듭니다. 지휘자는 일을 받으면 다음 네 가지를 합니다.

1. **제대로 알아들었는지 확인합니다** — 목표 · 문제 · 성공 기준을 자기 말로 다시 말하고, 사용자가 고칠 수 있게 합니다.
2. **직접 하는 편이 싸면 직접 합니다** — 에이전트는 비용보다 이득이 클 때만 띄웁니다.
3. **띄울 때는 등급을 정합니다** — 조각마다 model과 effort를 골라 한 줄로 알려 드립니다.
4. **결과를 직접 검증합니다** — 에이전트의 보고를 그대로 믿지 않고, 실행해서 확인한 것만 말합니다.

## 현재 상태 한눈에

| 항목 | 지금 |
|---|---|
| 버전 | **0.7.1** (릴리스 전) — [변경 기록](CHANGELOG.md) |
| 구성 | 명령 6 · Claude가 쓰는 스킬 4 · 역할 에이전트 7 · SessionStart 훅 1 |
| 검증 | 사례 41개 · 측정 51차례 · API $78.48 — [성능 지표](orchestra/evals/BENCHMARKS.md) |
| 로드맵 | 후보 28개 중 25개 판정 끝 (✅ 채택 10 · ☑️ 이미 됨 11 · ⏸️ 보류 3 · ❌ 기각 1), 📝 3개 남음 — [로드맵](ROADMAP.md) |
| 아직 못 잰 것 | 실제로 코드를 쓰는 병렬 군단(`team_build`), `/han_gul`이 고친 글을 사람이 더 좋아하는지, `/teachMe`로 배운 것을 더 오래 기억하는지, `/retro`로 고친 뒤 문제가 줄어드는지 |

새 기능은 **외부 주장을 후보로 두고 eval로 재 본 뒤, 효과가 확인된 것만** 넣습니다. 모델이 이미 잘하고 있는 일이라면 스킬에 문장을 더하지 않습니다.

## 설치

orchestra는 저장소 하나로 **Claude Code**와 **Codex**에 모두 설치됩니다. 지휘 절차(`orchestra/skills`)는 두 도구가 같이 쓰고, 부르는 법과 설치 명령만 다릅니다. 쓰는 도구의 절을 따라 하세요.

| | Claude Code | Codex |
|---|---|---|
| 설치 | `/plugin install orchestra@orchestra` | `codex plugin add orchestra@orchestra` |
| 부르는 법 | `/cue 맡길 일` | `$orchestra:cue 맡길 일` |
| 업데이트 | `/plugin marketplace update orchestra` | `codex plugin marketplace upgrade orchestra` |
| 지우기 | `/plugin uninstall orchestra@orchestra` | `codex plugin remove orchestra@orchestra` |

### Claude Code

1. Claude Code 프롬프트에 마켓플레이스를 추가하고 플러그인을 설치합니다.

   ```
   /plugin marketplace add 1ncarnati0n/orchestra
   /plugin install orchestra@orchestra
   ```

   설치 범위를 물으면 **사용자 범위**를 고르세요. 모든 프로젝트에 적용됩니다.

2. `/reload-plugins`를 실행하거나 새 세션을 엽니다.
3. `/cue 테스트 실패 원인을 찾아 주세요`처럼 불러 봅니다. 명령 목록은 [명령어](#명령어)에 있습니다.

**업데이트:** `/plugin marketplace update orchestra`를 실행한 뒤 `/reload-plugins`를 실행합니다.

### Codex

1. 터미널에서 마켓플레이스를 추가하고 플러그인을 설치합니다.

   ```sh
   codex plugin marketplace add 1ncarnati0n/orchestra
   codex plugin add orchestra@orchestra
   ```

2. 새 Codex 세션을 엽니다. `codex plugin list`에서 `orchestra@orchestra installed, enabled`가 보이면 설치된 것입니다.
3. `$orchestra:cue 테스트 실패 원인을 찾아 주세요`처럼 불러 봅니다.

**업데이트:** `codex plugin marketplace upgrade orchestra`를 실행한 뒤 `codex plugin add orchestra@orchestra`를 다시 실행하고, 새 세션을 엽니다.

Codex에서는 명령 이름이 다릅니다. 이 문서의 명령어는 Claude Code 기준이므로 아래 표로 바꿔 읽으세요.

| Claude Code | Codex | 하는 일 |
|---|---|---|
| `/cue` | `$orchestra:cue` | 지휘 |
| `/inYourOwnWords` | `$orchestra:in-your-own-words` | 알아들었는지 확인 |
| `/toMeMyAgents` | `$orchestra:to-me-my-agents` | 프로젝트에 맞는 에이전트 추천 |
| `/han_gul` | `$orchestra:han-gul` | 한국어 문체 · 교정 |
| `/teachMe` | `$orchestra:teach-me` | 가르치기 |
| `/retro` | 없음 | 지난 대화 돌아보기. Codex는 대화 기록 형식이 달라 아직 지원하지 않습니다 |

Codex에서 달라지는 점은 다음과 같습니다.

- **세션 시작 훅이 없습니다.** Claude Code는 세션을 열 때 "에이전트마다 model · effort를 지정하라"는 알림을 넣지만, Codex는 위 스킬을 불렀을 때만 지휘 절차를 따릅니다.
- **스킬은 위 표의 Codex 칸에 있는 다섯 개만 등록됩니다.** Claude Code에서 스스로 붙는 `prove_it` 같은 스킬은 Codex에서 저절로 붙지 않습니다.
- **모델 이름은 Codex 기준을 따릅니다.** 이 문서의 opus · sonnet · haiku 예시는 Claude 모델입니다. Codex는 판단량과 검증 비용 기준만 가져다 쓰고, 세션이 허용하는 모델과 추론 강도 안에서 고릅니다. 위임할 수 없는 세션에서는 직접 처리합니다.
- 자세한 적용 규칙은 [`orchestra/CODEX.md`](orchestra/CODEX.md)에 있습니다. 에이전트 구성을 저장하는 곳도 `.claude/agents/`가 아니라 `.codex/agents/<이름>.toml`입니다.

<details>
<summary>플러그인을 고치는 분께</summary>

- 지휘 절차는 `orchestra/skills`에서만 고칩니다. Codex 쪽 `orchestra/codex-skills`는 그 절차를 읽게 하는 연결 파일입니다.
- 버전을 올릴 때는 `orchestra/.claude-plugin/plugin.json`과 `orchestra/.codex-plugin/plugin.json`을 함께 올립니다.
- Codex 설치 검사: 저장소 루트에서 `python3 scripts/check_codex.py`를 실행합니다. 임시 Codex 홈에 설치해 스킬 다섯 개가 등록되는지 확인하고, 사용자 설정은 건드리지 않습니다.

</details>

## 빠른 시작

```
/inYourOwnWords 결제 취소 흐름에 부분 환불을 넣고 싶어
   → 제가 이해한 것: 목표 · 문제 · 성공 기준 · 가정 …        ← "맞아요" 하거나 고쳐 줍니다
/cue
   → 단독 처리: 파일 4개 · 약 120줄 — 에이전트 비용이 이득보다 큼
   (큰 구현이면) 에이전트 2개 (구현 builder-deep opus · xhigh, 검수 logic-reviewer sonnet · medium)
/inYourOwnWords agents
   → 에이전트별 판정: 맞음 / 좁음 / 넘침 / 어긋남
이 브랜치 PR 설명 써줘                                     ← prove_it 이 스스로 붙음
   → 돌린 명령 · 실제 결과(실패 포함) · 되돌릴 수 없는 위험(DROP COLUMN 등)과 사람 확인 요청
/teachMe 파이썬 기본값 인자가 왜 공유돼?
   → 한두 문장으로 답하고 내 코드에서 보여 줌             ← "연습"이라고 하면 문제를 냅니다
/retro
   → 여러 세션에서 되풀이된 불편 다섯 가지와 넣을 규칙     ← 고른 것만 고칩니다
```

프로젝트에서 한동안 작업한 뒤 `/toMeMyAgents`를 부르면, 그 프로젝트의 테스트 명령 · 포트 · 위험 영역을 반영한 에이전트 구성을 추천받을 수 있습니다.

## 명령어

사용자가 직접 부르는 명령은 여섯 개입니다. 다른 플러그인과 이름이 겹치면 `/orchestra:cue`처럼 앞에 플러그인 이름을 붙여 부르세요.

### `/inYourOwnWords [일 | deep <계획> | agents]` — 알아들었는지 확인

| | |
|---|---|
| 언제 | 큰 일을 시작하기 전, 요청이 모호할 때, 에이전트에게 맡기기 전 |
| 하는 일 | 목표 · 문제 · 성공 기준 · 가정을 **자기 말로 다시 말하고**, 줄마다 `[말함]` · `[추론]` · `[확인]`으로 출처를 표시합니다. 사용자가 확인하면 `의도 카드 (확인됨)`로 고정합니다 |
| 용어 | 같은 개념을 화면 · 코드 · 메시지에서 다르게 부르면(refund · reversal · chargeback) 실제로 헷갈릴 때만 짚고, 하나로 맞출 용어를 제안합니다. 승인하면 기존 화면 · 메일 글도 그 말로 바꿉니다 |
| `deep` | 계획에서 아직 정하지 않은 것을 차례로, 추천안과 함께 **남김없이** 묻습니다. 앞의 답에 달린 질문은 다음 차례로 미룹니다 |
| `agents` | 띄운 에이전트들이 각자 다시 말한 내용을 카드와 비교해 **맞음 / 좁음 / 넘침 / 어긋남**으로 판정합니다 |
| 효과 | 켬 1.00 대 끔 0.07 — 플러그인을 끄면 5번 중 4번은 확인 없이 파일부터 고쳤습니다 |

### `/cue <맡길 일>` — 지휘

| 순서 | 하는 일 |
|---|---|
| 0. 의도 확인 | 미정 사항이 있거나 크고 모호한 요청(새 기능 · 여러 파일)이면 먼저 묻습니다. 작고 분명한 일은 바로 합니다 |
| 1. 비용 관문 | 직접 할지 에이전트를 띄울지 고릅니다. 읽기 · 검토가 약 1만 줄 이하면 대개 `단독 처리:`로 직접 합니다 |
| 2. 배정 | 띄울 때는 조각마다 model · effort를 정하고 `에이전트 N개 (…)` 한 줄로 알립니다 |
| 3. 실행 | 물결(wave)마다 병렬로 띄웁니다. 동시에 최대 5개까지입니다 |
| 4. 검증 · 보고 | 결과를 직접 확인합니다. 두 번 실패하면 원인을 따져 등급이나 브리프를 바꿉니다 |

### `/toMeMyAgents [초점]` — 이 프로젝트에 맞는 에이전트

지금 프로젝트를 읽고 알맞은 에이전트 구성을 추천합니다. 승인하면 `.claude/agents/`에 파일을 만듭니다. 프로젝트에 맞지 않는 에이전트(예: 화면이 없는 프로젝트의 ui-reviewer)는 뺍니다.

### `/han_gul [문체 | 교정 | 다듬기] <파일 · 글>` — 한국어 문체 · 교정

| | |
|---|---|
| 언제 | 한국어 문서를 합니다체 · 해요체 · 이다체로 바꿀 때, 교정할 때, 쉬운 우리말로 다듬을 때 |
| 문체 | 문장 끝 어미만 바꿉니다. 제목 · 명사형 표 칸 · 코드 · 인용 · 고정 문자열은 그대로 둡니다 |
| 교정 (기본) | 맞춤법 · 사전에 없는 이중 피동(잊혀진 → 잊힌) 같은 오류와, 여러 자료가 같이 권하는 군더더기('-에 있어서', '모든 ~들')를 고칩니다 |
| 다듬기 | 이오덕식 쉬운 말 바꾸기(사용한다 → 쓴다)는 **제안으로만** 보여 주고, 사용자가 원할 때만 적용합니다 |
| 근거 | 이오덕 『이오덕의 글쓰기』 원칙과 고친 예, 이수열 · 김정선 · 국립국어원 자료. 규칙마다 출처와 확인 수준을 적었습니다 |

`han_gul`은 사용자가 직접 정한 이름이라, 명령을 `camelCase`로 짓는 규칙에서 예외로 두었습니다. Claude도 한국어 문서를 고칠 때 스스로 씁니다. 직접 비교에서 맞춤법 · 문체는 스킬 없이도 똑같이 잘했고, 군더더기 표현을 줄이는 데서만 차이가 났습니다(32/32 대 16/32). 그래서 그 부분을 이오덕의 다른 저서로 보완했습니다.

### `/teachMe [궁금한 것 | 연습 <주제> | 이어서]` — 가르치기

| | |
|---|---|
| 바로 답 (기본) | "이게 뭐지?"에 한두 문장으로 답하고, 내 설정이나 코드에서 보여 줍니다. 파일도 퀴즈도 만들지 않습니다 |
| 연습 | 문제를 하나씩 내고, 틀리면 답 대신 힌트부터 줍니다 |
| 이어 배우기 | `~/.orchestra/learning/<주제>.md`에 스스로 맞힌 것과 헷갈리는 것을 적어, 다음에 어느 폴더에서든 복습부터 이어 갑니다 |

틀리는 학습자와 실제로 여러 차례 대화시켜 보니, 스킬이 없으면 첫 오답에 바로 답을 말하고 다른 폴더에서는 지난 기록을 찾지 못했습니다(7항목 × 2회, 켬 14/14 대 끔 6/14). 사람이 더 오래 기억하는지는 아직 재지 못했습니다.

### `/retro [최근 며칠 | 프로젝트 이름]` — 지난 대화 돌아보기

| | |
|---|---|
| 찾기 | 이 컴퓨터의 대화 기록에서 직접 하신 말을 모두 읽고, 2개 이상의 세션에서 되풀이된 불편과 도구 오류를 추립니다 |
| 견주기 | 이미 규칙이 있는지, 규칙이 있는데도 다시 나왔는지 확인합니다 |
| 제안 | 많아야 다섯 가지(도구 오류는 세 가지)를 날짜와 인용, 넣을 문장과 함께 보여 줍니다. **고르신 것만 고칩니다** |

기본 범위는 모든 프로젝트의 최근 30일입니다. 스크립트는 기록을 밖으로 보내지 않지만, Claude가 읽는 내용은 평소 대화처럼 모델에 전달됩니다. 실제 기록 45일치로 비교하니 되풀이된 문제 8개 중 평균 7.0개를 찾았고, 그냥 부탁하면 4.7개였습니다. 고친 뒤 문제가 실제로 줄어드는지는 아직 재지 못했습니다.

### Claude가 스스로 쓰는 스킬

아래 스킬은 모두 `user-invocable: false`라서 슬래시 메뉴에 나오지 않고, 필요할 때 Claude가 알아서 씁니다. 사용자가 부르는 명령은 `camelCase`로, 숨긴 스킬은 `snake_case`로 이름을 짓고, 한 낱말이면 그대로 둡니다.

| 스킬 | 하는 일 |
|---|---|
| `orchestra:pick_model` | model · effort 기준 원본: 띄울지 판단, 세 축, 표, 애매한 경우, 실패 원인별 조치 |
| `orchestra:prove_it` | 실행으로 증명한 것만 말하기. PR 설명은 돌린 테스트 결과(실패 포함)와 되돌릴 수 없는 위험, 버그 검토는 실행으로 확인한 지적만 |
| `orchestra:team_build` | 큰 변경(swarm 형태) 절차: 의도 확인 → 검토 팀 → 결정 문서 → P0 → 물결별 구현 → 통합 · 재검수 → 눈으로 확인 관문 |
| `orchestra:ux_verify` | UX 검증: 근거가 없거나 엇갈리는 주장은 받아들이거나 버리지 않고, 실제 사용자 5~8명으로 정할 시험 계획을 냅니다 |

## 동작 방식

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

### 형태 — 일의 모양에 따라 편성이 정해집니다

| 형태 | 언제 | 기본 편성 |
|---|---|---|
| **단독** | 작은 일, 읽기 · 검토 약 1만 줄 이하 | 에이전트 없이 본 세션이 함 (가장 흔함) |
| scout | 고치기 전에 위치 · 현황 파악 (다른 형태의 앞 단계) | Explore 1~3 병렬 |
| sweep | 일괄 치환 · 이름 바꾸기 | mechanic N 병렬 |
| fix | 버그 | Explore → builder → (위험하면) logic-reviewer |
| feature | 중간 크기 기능 | builder 1~2 → reviewer |
| ui | 화면 변경 | builder → ui-reviewer → 사용자 눈 확인 |
| swarm | 여러 조각으로 나눌 큰 변경 | `team_build` 절차 전체 |

동시에 도는 에이전트는 최대 5개입니다. 큰 일, 6개 이상이 필요한 일, 되돌리기 어려운 일은 먼저 알리고 승인을 받습니다.

### model · effort를 고르는 세 축

| 축 | 묻는 것 | 정하는 것 |
|---|---|---|
| 판단량 | 정해진 패턴을 따르나, 새로 설계해야 하나 | **model** (haiku → sonnet → opus) |
| 틀렸을 때 비용 | 법 · 금액 · 데이터 삭제 · 보안처럼 되돌리기 어렵나 | **effort** 올림 |
| 검증 쉬움 | 테스트 · grep · 눈으로 바로 확인되나 | 쉬우면 **effort** 내림 |

실패하면 원인부터 따집니다. 잘못 알아들었다면 브리프를 고치고, 추론이 부족했다면 effort, model 순서로 올립니다. 기준표 원본은 [`pick_model/SKILL.md`](orchestra/skills/pick_model/SKILL.md) 한 곳에만 있습니다.

### 에이전트 7종

frontmatter에 적힌 model · effort는 기본값일 뿐이고, 실제로 띄울 때마다 세 축으로 다시 지정합니다.

| 에이전트 | 기본 | 역할 |
|---|---|---|
| `orchestra:Explore` | haiku · low | 빠른 읽기 전용 탐색 (내장 `Explore`와 별개) |
| `orchestra:mechanic` | haiku · low | grep · 이름 바꾸기 · 재기 같은 기계적 일 |
| `orchestra:researcher` | sonnet · medium | 문서 · 사례 조사, 차이표 |
| `orchestra:builder` | sonnet · medium | 정해진 패턴을 따르는 구현 |
| `orchestra:ui-reviewer` | sonnet · medium | 앱을 띄워 UI 검수 (보고만) |
| `orchestra:logic-reviewer` | sonnet · medium | 업무 로직 검수 (읽기 전용) |
| `orchestra:builder-deep` | opus · medium | 새 상태 모델 · 구조 변경 · 까다로운 로직 구현 |

프로젝트의 `.claude/agents/`에 같은 이름의 에이전트가 있으면 프로젝트 쪽이 우선합니다. 테스트 명령 · 포트 · 도메인 규칙 · 용어를 넣고 싶다면 `/toMeMyAgents`로 만들거나, 같은 이름의 파일을 직접 두면 됩니다.

### 훅

세션이 시작될 때(SessionStart) "에이전트를 띄울 때 model · effort를 명시한다"는 요지 한 줄만 컨텍스트에 넣습니다.

## 검증 결과

`claude plugin eval`(CLI 명령)로 플러그인을 **켠 상태와 끈 상태**에서 같은 사례를 돌려 비교합니다. 0.5.0~0.7.0은 이 방법으로 sonnet에서 쟀고(opus로 잰 값은 따로 표시), 0.7.1은 API 키 없이 Claude Code 세션을 직접 띄워 비교했습니다. 숫자 원본과 측정별 상세는 [BENCHMARKS.md](orchestra/evals/BENCHMARKS.md)에 있습니다.

| 기능 | 켬 | 끔 | 한 줄 |
|---|---|---|---|
| `/inYourOwnWords` 의도 확인 | **1.00** | 0.07 | 끄면 5번 중 4번은 확인 없이 파일부터 고침 (opus는 0.78 대 0.33) |
| `/cue` 미정 사항 먼저 묻기 | **질문 3/3** | 구현 3/3 | 켜면 파일을 고치지 않고 추천안과 함께 질문함 |
| `/cue` 크고 모호한 요청 (0.7.0) | **확인 3/3** | 구현 시도 3/3 | '미정'이라는 말이 없어도 새 기능 · 여러 파일이면 먼저 확인함. 작은 일은 전처럼 바로 함 |
| `/inYourOwnWords` 엇갈린 용어 (0.7.0) | **5/6** | 0/3 | 섞인 이름을 짚고 맞출 용어를 제안함. 엇갈림이 없는 사례를 잘못 짚은 경우 0/9 |
| `prove_it` PR 설명 (0.7.0) | **3/3** | 1/3 | 테스트를 실제로 돌리고 실패를 숨기지 않음 |
| `prove_it` 검토 미끼 거르기 (0.7.0) | 3/3 | 3/3 | 실행하면 반증되는 지적을 버그로 올리지 않음. 효과는 작거나 불분명 |
| `pick_model` model · effort 명시 | **1.00** | 0.25 | opus도 같음 |
| `builder-deep` 기본 등급 (0.7.1) | medium 15/15 | high 15/15 | 켬 · 끔이 아니라 등급 비교. 숨긴 테스트 결과는 같고 medium이 비용 약 12% · 시간 약 29% 적음 (각 2회) |
| `/teachMe` 실제 대화 (0.7.1) | **14/14** | 6/14 | 답 대신 힌트, 확인 문제, 어느 폴더에서든 이어 가기 (각 2회) |
| `/retro` 되풀이된 문제 찾기 (0.7.1) | **7.0개** | 4.7개 | 8개 중 찾은 수(켬 2회 · 그냥 부탁 3회). 찾을 것의 예시를 빼도 6.0개 |
| `/inYourOwnWords deep` (0.7.1) | 11.0개 | 10.3개 | 짚은 결정 수(11개 중). 차이는 작음 |
| `/inYourOwnWords` 용어 맞추기, 구현까지 (0.7.1) | **4/4** | 0/4 | 구현 뒤 화면과 메일이 한 말로 맞음. 비교 대상은 용어 문단만 뺀 스킬 |
| `/toMeMyAgents` 맞춤 구성 | **1.00** | 0.33 | 프로젝트에 안 맞는 에이전트를 뺌 |
| `/cue` 비용 관문 | 같음 | 같음 | 결과는 같고 비용은 같거나 절반 (3,300 · 5,600 · 21,000줄 검토) |
| `ux_verify` UX 검토 (0.7.1에서 줄임) | **6/6** | 0/6 | 근거가 없을 때 시험 계획을 냄. 다른 UX 지적은 플러그인 없이도 45/45로 같음 |

> [!IMPORTANT]
> **한계가 있습니다.** 사례마다 대부분 3번씩만 돌렸기 때문에 3/3 대 0/3처럼 큰 차이만 의미 있는 신호로 봅니다. 대부분의 사례는 프롬프트 한 번으로 끝나고, 여러 차례 주고받는 대화는 `/teachMe` · `deep` · 용어 맞추기에서만 쟀습니다. 0.7.1의 비교는 채점을 본 세션이 한 것이 많습니다. 에이전트 군단이 단독 작업보다 결과를 낫게 만든 사례는 아직 없고, 실제로 코드를 쓰는 병렬 군단(`team_build`)은 재지 못했습니다.

## 개선 방식과 로드맵

영상 · 플러그인 · 글에 나온 경험적 주장을 **후보**로 두고, 측정하기 전에 가설 · 사례 · 통과 규칙을 적어 두고 eval로 잽니다. 이긴 것만 플러그인에 넣습니다.

```mermaid
flowchart LR
    A[외부 주장] --> B[가설 · 통과 규칙<br/>측정 전에 적음]
    B --> C{지금 플러그인으로<br/>여지 확인}
    C -- 이미 통과 --> D[☑️ 이미 됨<br/>문장 안 더함]
    C -- 실패 --> E[스킬 수정 후<br/>고치기 전 대 고친 뒤]
    E --> F{회귀 관문}
    F -- 분명한 신호 --> G[✅ 채택]
    F -- 애매 · 회귀 --> H[⏸️ 보류]
```

### 지나온 단계

| 단계 | 결과 | 쓴 돈 |
|---|---|---|
| 1단계 · 시작 전 정렬 | ✅ A2 크고 모호한 요청은 확인부터 · ✅ A3 엇갈린 용어 짚기 · ☑️ A1 질문 라운드 | $4.57 |
| 2단계 · 문장 대신 검증 | ✅ B3 PR 설명에 증거 · 위험 · ✅ B2 실행으로 증명된 지적만 (`prove_it` 탄생) · ☑️ B1 지적을 검사로 | $4.27 |
| 3단계 · 가볍게 유지 | ☑️ B5 전제 의심하기 · ⏸️ D1 문장 빼 보기 · ⏸️ L1 영어 번역 (cue만 채택, 토큰 약 5%↓) | $2.63 |
| Opus 5.6 맞춤 (0.7.1) | ✅ M1 opus 기본 effort medium · ✅ M2 부딪치는 지시 정리 · ☑️ M3 덜 멈추기 문장 | $3.70 |
| 새 명령 (0.7.1) | ✅ T1 `/teachMe` · `deep` · ✅ R1 `/retro` · ✅ H2 `/han_gul` 보완 · ☑️ N3 `/handoff`는 차이가 없어 넣지 않음 | 구독 ($0) |
| 줄이기 (0.7.1) | ✅ U1 `ux-researcher` 삭제 · `ux_verify` 축소 · ⏸️ E1 작게 짓기 (코드는 줄지만 오류 안내가 나빠짐) | 구독 ($0) |
| 이미 잘하는 것 (0.7.1) | ☑️ N1 최소 변경 · N2 끝났다는 보고의 증거 · N4 전제 확인 · B4 주석 줄이기 · T2 디버깅 규칙 · H1 맞춤법 · 문체 | 구독 ($0) |
| 실제 기록 (0.7.1) | ❌ C1 긴 세션: 15만 토큰을 넘어도 바로잡는 말이 뚜렷이 늘지 않음 (13.7% 대 18.2%) | 구독 ($0) |

### 남은 후보

| id | 후보 | 측정 | 예상 비용 |
|---|---|---|---|
| F1 | `prove_it` 증거를 명령 + 실제 출력 원문 블록으로 | eval | $1.2 |
| F2 | 개요 문장을 뺀 집중형 스킬 (cue · inYourOwnWords 축약) | eval | $2 |
| F3 | 리뷰를 2단계로 순서대로 (spec 준수 → 코드 품질) | eval | $1.5 |

세 후보 모두 실제 대화 기록(`/retro`)에서는 필요하다는 신호가 보이지 않아 급하지 않습니다.

API 예산은 누적 $80에 이르면 멈추고 사용자에게 묻고, $90은 넘기지 않습니다. 지금까지 $78.48을 썼습니다. 2026-12-22부터는 API 키를 쓰지 않고 Claude Code 세션에서 직접 비교합니다(표의 비용은 API로 잴 때의 추정값). 후보별 가설 · 통과 규칙 · 결과 전문과 예산 막대, 준비 상태는 [ROADMAP.md](ROADMAP.md)에서 볼 수 있습니다.

## 문서 지도

| 문서 | 읽을 때 | 내용 |
|---|---|---|
| **README.md** (이 문서) | 처음 | 무엇이고 어떻게 쓰나, 검증 요약 |
| [ROADMAP.md](ROADMAP.md) | 앞으로 무엇을 할지 | 한눈에(진행 · 예산) · 다음 후보 · 일하는 방식 · 후보 상세 · 출처 · 기록 |
| [CHANGELOG.md](CHANGELOG.md) | 무엇이 바뀌었나 | 버전 목록 표, 버전별 변경과 그 버전의 성능 |
| [BENCHMARKS.md](orchestra/evals/BENCHMARKS.md) | 숫자를 확인할 때 | 현재 성능 · 기능별 판정 · 사례 · 측정 51차례 상세 · 측정 방법과 한계 |

README를 뺀 세 문서는 원본 YAML에서 자동으로 만듭니다. 고칠 때는 원본을 고친 뒤 `python3 scripts/render_docs.py`를 실행하세요(검사만 하려면 `--check`).

| 원본 | 만드는 문서 |
|---|---|
| [`roadmap.yml`](roadmap.yml) | ROADMAP.md |
| [`versions.yml`](versions.yml) | CHANGELOG.md |
| [`orchestra/evals/metrics.yml`](orchestra/evals/metrics.yml) | BENCHMARKS.md |

## 구조

```
.claude-plugin/marketplace.json     # Claude Code 마켓플레이스
.agents/plugins/marketplace.json    # Codex 마켓플레이스
roadmap.yml · versions.yml   # 원본 → ROADMAP.md · CHANGELOG.md (생성 파일)
scripts/render_docs.py       # YAML → md 렌더 · 검사
scripts/check_codex.py       # Codex 설치 검사 (임시 홈)
orchestra/
├── .claude-plugin/plugin.json
├── .codex-plugin/plugin.json   # Codex 플러그인 (세션 시작 훅 없음)
├── CODEX.md       # Codex 적용 규칙
├── codex-skills/  # Codex용 연결 파일 5개 → skills/의 공통 절차를 읽음
├── agents/            # 역할 에이전트 7종
├── hooks/             # SessionStart
├── evals/             # 사례 41개 · metrics.yml(지표 원본) · BENCHMARKS.md(생성 파일)
└── skills/
    ├── inYourOwnWords/
    ├── cue/
    ├── toMeMyAgents/
    ├── pick_model/
    ├── team_build/
    ├── prove_it/      # PR 설명 · 검토 지적은 실행으로 증명
    ├── retro/         # 지난 대화 돌아보기. scripts/user_messages.py
    ├── teachMe/       # 가르치기 (메모는 ~/.orchestra/learning)
    ├── han_gul/       # 한국어 문체 · 교정. references/munche.md · rules.md · ioduk.md
    └── ux_verify/     # 근거가 없으면 시험 계획
```

## 출처 · 라이선스

[MIT](LICENSE) © 2026 1ncarnati0n

`/inYourOwnWords`는 Lauren Tan([@poteto](https://x.com/poteto))의 pstack [`/in-your-own-words`](https://github.com/cursor/plugins/tree/main/pstack) 스킬(MIT)을 바탕으로, 성공 기준 · 가정 표시 · 의도 카드 · 에이전트 어긋남 검사를 더해 확장했습니다. 질문 라운드 방식은 Matt Pocock의 `grilling` 스킬을 참고했습니다.

`/teachMe`는 Matt Pocock의 `teach`와 Lauren Tan의 pstack `teach`를, `/inYourOwnWords deep`은 Matt Pocock의 `grilling`을 바탕으로 새로 썼습니다(모두 MIT).

`prove_it`과 0.7.0 후보들은 Lauren Tan의 발표(실행 · 검증 중심), Matt Pocock의 `pr` · `grilling` 스킬, 관련 영상 · 논문의 주장을 후보로 삼아 직접 측정한 뒤 넣었습니다. 출처별 주장과 측정 결과는 [ROADMAP.md](ROADMAP.md)의 출처 표에 있습니다.

`/han_gul`은 이오덕의 글쓰기 원칙(입말로, 쉽고 정확하게, 꾸미지 않고)을 바탕으로 합니다. [`references/ioduk.md`](orchestra/skills/han_gul/references/ioduk.md)에 실은 『이오덕의 글쓰기』(이오덕, 양철북, 2017) 인용문은 저작권자와 출판사의 허락을 받아 실은 것으로, **MIT 라이선스에 포함되지 않습니다.** 다른 저자(이수열 · 김정선 등)의 주장은 요약으로만 적고 출처를 달았습니다.
