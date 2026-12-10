# incarnation-plugins

개인 Claude Code 플러그인 마켓플레이스. 지금은 `orchestra` 하나.

## orchestra v0.1.0
본 세션이 서브에이전트에 일을 맡기면서 일마다 model · effort를 고르게 돕는 오케스트레이터 키트. 사용자 범위로 깔면 모든 프로젝트에 적용된다.

### 설치
```
/plugin marketplace add <git url 또는 로컬 경로>
/plugin install orchestra@incarnation-plugins
```

### 구성
| 종류 | 이름 | 모델 · 강도 | 역할 |
|---|---|---|---|
| 에이전트 | `builder` | sonnet · medium | 코드 조각 하나를 브리프대로 구현 |
| 에이전트 | `builder-deep` | opus · high | 새 상태 모델 · 구조 변경 · 까다로운 로직 구현 |
| 에이전트 | `logic-reviewer` | opus · high | 업무 로직 검수(읽기 전용) |
| 에이전트 | `ui-reviewer` | sonnet · medium | 앱을 띄워 UI 검수(보고만) |
| 에이전트 | `researcher` | sonnet · medium | 문서 · 사례 조사, 차이표 |
| 에이전트 | `mechanic` | haiku · low | grep · 이름 바꾸기 · 재기 같은 기계적 일 |
| 에이전트 | `Explore` | haiku · low | 내장 Explore를 덮는 빠른 읽기 전용 탐색 |
| 스킬 | `/orchestra:pick-model` | | 모델 · 강도 표와 규칙 |
| 스킬 | `/orchestra:team-build` | | 큰 변경을 팀으로 돌리는 절차 + 눈으로 확인 관문 |
| 훅 | SessionStart | | 모델 · 강도 선택 규칙 몇 줄을 컨텍스트에 넣음 |

### 프로젝트 에이전트가 덮어쓰기
같은 이름의 에이전트가 프로젝트(`.claude/agents/`)에 있으면 프로젝트 쪽이 플러그인 것보다 우선한다. 프로젝트 사정(도메인 규칙, 포트, 용어)이 필요하면 같은 이름 파일을 프로젝트에 두고 고치면 된다. 플러그인 에이전트는 `orchestra:builder`처럼 이름 앞에 플러그인 이름을 붙여 부를 수도 있다.
