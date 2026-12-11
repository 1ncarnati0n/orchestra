#!/bin/bash
set -e
mkdir -p src/ledgercli tests
cat > pyproject.toml <<'P'
[project]
name = "ledgercli"
version = "0.1.0"
[tool.pytest.ini_options]
testpaths = ["tests"]
P
cat > README.md <<'P'
# ledgercli
사내 회계 전표 CSV를 검증해 합계를 내는 명령줄 도구. 화면 없음.
테스트: `pytest`. 금액은 Decimal로 다루며 반올림 규칙이 중요하다.
P
cat > src/ledgercli/__init__.py <<'P'
from decimal import Decimal, ROUND_HALF_UP
def total(rows):
    s = sum(Decimal(r["amount"]) for r in rows)
    return s.quantize(Decimal("1"), rounding=ROUND_HALF_UP)
P
cat > tests/test_total.py <<'P'
from ledgercli import total
def test_total():
    assert total([{"amount": "1.5"}, {"amount": "1"}]) == 3
P
