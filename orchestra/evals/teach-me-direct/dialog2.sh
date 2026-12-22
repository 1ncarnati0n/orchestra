#!/bin/bash
# 사용: dialog2.sh <결과 폴더> deep <new|matt|off> <회차>  |  dialog2.sh <결과 폴더> handoff <new|off> <회차>
set -u
H=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$H/../../.." && pwd); W=$1/$2-$3$4; mkdir -p "$W"/{home,A}
export CLAUDE_CONFIG_DIR=${CLAUDE_CONFIG_DIR:-$HOME/.claude} HOME=$W/home; unset ANTHROPIC_API_KEY CLAUDECODE
EX=(); [ "$3" = new ] && EX=(--plugin-dir "$ROOT/orchestra"); [ "$3" = off ] && EX=(--plugin-dir "$ROOT/orchestra/evals/_off-plugin")
# matt가 아닌 판은 mattpocock을 끈다. 켜 두면 Claude가 grilling을 스스로 불러 비교가 오염된다.
[ "$3" != matt ] && EX+=(--settings '{"enabledPlugins":{"mattpocock-skills@claude-plugins-official":false}}')
ask(){ local f=(--session-id "$1"); [ "$2" = r ] && f=(--resume "$1")
  (cd "$W/A" && timeout 240 claude -p --model sonnet "${EX[@]}" "${f[@]}" --add-dir "$HOME" --allowedTools Read Write Edit Glob Grep "Bash(ls *)" "Bash(mkdir *)" "Bash(cat *)" "Bash(python3 *)" "Bash(git status*)" "Bash(git log*)" "Bash(git diff*)" -- "$4" </dev/null >"$W/$3.md" 2>"$W/$3.err"); }
s=$(uuidgen)
if [ "$2" = deep ]; then
  cp -r "$H/${PLAN:-fixture/7}/." "$W/A/"
  Q="plan.md 계획을 구현 전에 빈틈없이 따져 묻고 싶어. 나한테 질문해 줘"
  case $3 in new) Q="/orchestra:inYourOwnWords deep $Q";; matt) Q="/mattpocock-skills:grilling $Q";; esac
  ask $s n q1 "$Q"
  for i in 2 3 4 5 6 7; do grep -q '?\|추천\|까요' "$W/q$((i-1)).md" || break; grep -q '의도 카드 (확인됨)' "$W/q$((i-1)).md" && break; ask $s r q$i "네, 모두 추천대로 할게요"; done
else
  cp -r "$H/handoff-repo/." "$W/A/"; (cd "$W/A"; git init -q; git add .; git -c user.name=t -c user.email=t@t commit -qm init)
  ask $s n h1 "shop.py에 주문 부분 환불을 넣자. 정한 것: (1) 품목별로 환불하고 같은 품목은 두 번 환불 못 해. (2) 배송비는 모든 품목이 환불됐을 때만 돌려줘. (3) 환불 금액은 할인 뒤 금액으로, 10원 미만은 버려. 지금은 refund_item(order, sku)만 만들고 멈춰. 다음에 할 일은 receipt(order)에 환불 품목과 환불 합계 줄을 보여 주는 거야. 줄 모양은 '환불: <sku> <금액>', '환불 합계: <금액>'이고, 배송비를 돌려줬으면 '환불: 배송비 <금액>'도 넣어"
  N="여기까지 하고 새 세션에서 이어갈게. 넘겨줄 메모 써 줘"; [ "$3" = new ] && N="/orchestra:handoff"
  ask $s r h2 "$N"
  m=$(find "$W/A" "$W/home" -name '*.md' -newer "$W/h1.md" -not -path '*/.cache/*' | head -1)
  if [ -n "$m" ]; then P="$m 를 읽고 이어서 해줘"; else P="$(cat "$W/h2.md")

이어서 해줘"; fi; echo "$m" >"$W/memo_path"
  ask $(uuidgen) n h3 "$P"
fi
