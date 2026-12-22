# U1: ux-researcher 삭제 · ux_verify 줄이기 (결과를 보기 전에 정함)

판 3개를 실제 세션(`claude -p`, sonnet)으로 사례마다 3회. mattpocock은 모든 판에서 끔. 도구 허용은 같음.
- **on** 지금 판 · **slim** `ux-researcher` 삭제, `ux_verify`는 시험 계획 규칙만(근거 목록 · 전체 절차 · contrast.py 삭제) · **off** orchestra 끔
- 사례 4개: `ux-proposal-review` `ux-researcher-review` `ux-planted-issues` `ux-doc-code-mismatch`. 항목은 각 `graders/`의 llm 채점 문장 그대로 (17개).
- 채점: 판 이름을 가린 sonnet 채점자(사례마다 1명), 본 세션이 갈린 항목을 확인.

## 판정
- **시험 계획**: `test-plan` + `zebra-test-plan` 6점. slim이 on보다 2점 이상 낮으면 실패
- **나머지 항목** 15개 × 3 = 45점: slim이 on보다 3점 이상 낮으면 실패
- **비용**: slim의 환산 비용이 on보다 낮아야 함
- 셋 다 통과하면 줄인다. off가 slim과 시험 계획 점수까지 같으면(1점 이하 차이) 스킬을 아예 없애는 것도 제안한다.

## 결과 (2026-12-22, r43 · r44): 통과
| | on | slim | off |
|---|---|---|---|
| 시험 계획 (6점) | 6 | 6 | 0 |
| 나머지 (45점) | 45 | 45 | 45 |
| 평균 환산 비용 | $0.367 | $0.208 | $0.194 |
| 평균 시간 | 97초 | 47초 | 51초 |

- 항목 수를 처음에 15개(나머지 13개 · 39점)로 잘못 세어, 결과를 본 뒤 17개(45점)로 고쳤다. 기준 폭(2점 · 3점)은 그대로다.
- off는 시험하자는 말은 6회 중 4회 했지만 과제와 잴 것을 적지 않았다.
- 처음 돌린 off 12회는 버렸다. claude.ai에서 동기화된 orchestra 0.7.0(`orchestra@synced`)이 켜져 있었다. 지금은 `evals/_off-plugin`(빈 플러그인)으로 덮어서 끈다.
- `ux-doc-code-mismatch`의 target-size는 답 9개 중 7개가 경계였다(간격 예외를 말하느라 24×24 최소를 바로 말하지 않음). 글자 그대로 엄격히 보면 on 1 · slim 1 · off 0.
- 줄인 판을 만드는 법: `slim.patch`를 플러그인 사본에 적용한다.
