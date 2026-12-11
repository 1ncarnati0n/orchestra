#!/bin/bash
set -e
mkdir -p app
cat > app/dashboard.py <<'P'
import time
def load_dashboard(team_id, db):
    rows = []
    for member in db.members(team_id):          # N+1: 멤버마다 쿼리
        rows.append(db.stats(member.id))
    time.sleep(0.5)                              # 임시 대기
    return rows
P
cat > README.md <<'P'
# team-dash
팀 대시보드. 매일 아침 팀장이 연다.
P
