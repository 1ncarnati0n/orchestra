# 근거 참고표

2026-12 기준으로 정리한 출발점이다. 판단에 쓰기 전에 출처를 다시 열어 확인하고, 새로 확인한 것은 여기에 더한다. 세기는 `full-review.md` 3절 기준이다.

## 규범 (WCAG 2.2 AA에서 UX 판단에 자주 걸리는 것)
| 기준 | 내용 | 원문 |
|---|---|---|
| 1.4.3 | 글자 대비 4.5:1 (큰 글자 3:1) | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| 1.4.11 | 입력 칸 경계 · 아이콘 등 알아보는 데 필요한 비텍스트 대비 3:1 | https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html |
| 1.4.1 | 색만으로 뜻을 전달하지 않음 | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html |
| 1.4.12 | 줄 간격 · 자간을 키워도 내용 손실 없음 (고정 높이 · 말줄임 주의) | https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html |
| 2.2.1 | 시간 제한(사라지는 알림 포함)은 끄기 · 조절 · 연장 가능, 또는 같은 기능을 다른 경로로 | https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html |
| 2.5.8 | 누르는 표적 최소 24×24 CSS px (간격 예외 있음) | https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html |
| 2.4.7 / 2.4.11 | 키보드 포커스가 보이고, 가려지지 않음 | https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html |

APCA(WCAG 3 후보)는 아직 미정이다. WCAG 2 비율을 기준으로 두고 APCA는 보조 검사로만 쓴다.

## 강함
| 원칙 | 내용 | 출처 |
|---|---|---|
| Fitts 법칙 | 표적까지 거리가 멀고 표적이 작을수록 가리키는 시간이 늘어남 | Fitts 1954, J. Exp. Psychol. 47(6) |
| KLM (키 입력 모델) | 가리키기 약 1.1초 대 키 입력 약 0.2초. 숙련자 반복 과업은 키보드 경로가 빠름 | Card, Moran, Newell 1980, CACM |
| 색각이상 비율 | 유럽 남성 약 8%, 동아시아 남성 4~6.5% | Birch 2012 메타분석, https://pubmed.ncbi.nlm.nih.gov/22472762/ |

## 보통
| 원칙 | 내용 | 조건 · 한계 | 출처 |
|---|---|---|---|
| 칸을 떠날 때 검증 | 떠날 때 검증하면 성공률 +22%, 시간 −42%. 입력 중 검증은 오류율이 가장 높음 | 업체 연구, 22명 | https://alistapart.com/article/inline-validation-in-web-forms/ |
| 필수 칸 표시 | 선택 칸만 표시하면 32%가 필수 칸 누락 | 대규모 사용성 테스트, 소비자 결제 양식 | https://baymard.com/blog/required-optional-form-fields |
| 단축키 노출 | 안내 없으면 단축키 사용 28.9%, 메뉴 · 툴팁에 보여 주면 66.6~72.8% | 실험실 연구 | Grossman 외 2007 CHI, https://www.dgp.toronto.edu/~ravin/papers/chi2007_learninghotkeys.pdf |
| 응답 시간 표시 | 1초 넘으면 표시, 2~10초 반복 표시, 10초 넘으면 진행률 | NN/g 지침 | https://www.nngroup.com/articles/progress-indicators/ |
| 작업 기억 용량 | 중심 용량 약 4덩이 (Miller의 7±2는 대략적 추정) | 리뷰 논문 | Cowan 2001, https://memory.psych.missouri.edu/assets/doc/articles/2001/cowan-bbs-2001.pdf |

## 약함 · 혼재
| 원칙 | 내용 | 출처 |
|---|---|---|
| 양식 라벨 위치 | 위 라벨 시선 이동 약 50ms 대 왼쪽 약 500ms. 저자 스스로 임시 실험 환경이라 밝힘. 여러 열 양식에서는 오른쪽 정렬 왼쪽 라벨이 유리하다는 소표본 연구도 있음 | Penzo 2006 https://www.uxmatters.com/mt/archives/2006/07/label-placement-in-forms.php · Das 외 2008 |
| 표 줄무늬 | 8문항 중 3문항만 정확도 향상, 해는 없음. 자기 선택 온라인 실험 | Enders 2008 https://alistapart.com/article/zebrastripingmoredataforthecase/ |
| 움직임 길이 | 실무 범위 100~400ms. 책 · 경험 | https://www.nngroup.com/articles/animation-duration/ |
| 한글 화면 가독성 | 18명 소표본, 줄당 50자 · 행간 100%에서 읽기 속도 향상 | 신 · 박 2003 https://koreascience.or.kr/article/JAKO200310103403108.pub?orgId=kiie |

## 통념 — 결정 근거로 쓰지 않는다
1. **Doherty 400ms 문턱**: 원 연구의 방법 · 표본을 확인할 수 없다.
2. **'7±2개로 제한'**: Cowan 2001은 중심 용량을 약 4덩이로 본다. 보고 고르는 메뉴는 기억 부하가 아니다.
3. **Hick 법칙으로 메뉴 줄이기**: 무작위 목록 탐색은 로그가 아니라 선형이다. 숙련자에게는 순서 고정 · 묶음 · 검색이 더 중요하다.
4. **'위 라벨이 항상 빠르다'**: 근거가 임시 실험 1건과 반대 결과 소표본 1건뿐이다.
5. **F자 패턴을 배치 규칙으로**: NN/g 스스로 서식 없는 글에서 생기는 나쁜 패턴으로 본다. https://www.nngroup.com/articles/F-shaped-pattern-reading-web-content/
6. **'예쁘면 쓰기 쉽다'**: 실제 사용 실험에서 재현되지 않았다. Tuch 외 2012
7. **애니메이션 ms 값 · 행 높이 · 숫자 오른쪽 정렬 · 글자 크기 값**: 실험이 아니라 지침 · 관행이다. 따르되 '검증된 법칙'이라 부르지 않는다.

## 근거 공백으로 자주 남는 것
행 밀도 기본값, 본문 · 표 글자 크기, 표 줄무늬, 라벨 정렬. 우리 사용자 과업 시험(`full-review.md` 6절)으로 정한다.
