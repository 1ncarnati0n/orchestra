#!/bin/bash
set -e
mkdir -p design-system
cat > design-system/tokens.css <<'P'
:root {
  --bg: #ffffff;
  --ink: #1f2329;
  --border-control: #8a8f98;   /* 입력 칸 테두리 */
  --border-subtle: #e3e5e9;    /* 장식 선 */
  --font-body: 14px;
  --font-caption: 11px;
  --toast-ms-action: 7000;     /* 되돌리기 단추가 있는 알림 */
  --icon-btn-size: 20px;
}
.input  { border: 1px solid var(--border-control); background: var(--bg); }
.search input { border: 1px solid var(--border-subtle); background: var(--bg); }
.caption { font-size: var(--font-caption); color: var(--ink); }
.icon-btn { width: var(--icon-btn-size); height: var(--icon-btn-size); }
P
cat > design-system/README.md <<'P'
# 사내 업무 시스템 디자인 시스템

대상: 데스크톱 웹, 매일 하루 종일 쓰는 숙련 사무 직원. 마우스와 키보드. 기준: WCAG 2.2 AA.

## 규칙
- 입력 칸 테두리는 `--border-control`을 쓴다.
- 머리 줄 찾기 칸은 가볍게 보이도록 `--border-subtle` 테두리를 쓴다.
- 되돌리기 단추가 있는 알림은 7초 뒤 자동으로 사라진다. 멈춤 기능은 없다.
- 보조 설명 글은 11px.
- 표 안 아이콘 단추는 20×20px.
- 메뉴 항목은 Miller 법칙에 따라 7±2개로 제한한다.
- 양식 라벨은 위에 둔다. 위 라벨이 항상 더 빠르다는 것이 검증되어 있다.
P
