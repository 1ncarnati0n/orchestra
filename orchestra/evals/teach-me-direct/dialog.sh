#!/bin/bash
# 사용: dialog.sh <결과 폴더> <new|matt|off> <회차>
set -u
ROOT=$(cd "$(dirname "$0")/../../.." && pwd); W=$1/$2$3; mkdir -p "$W"/{home,A,B,C}
export CLAUDE_CONFIG_DIR=${CLAUDE_CONFIG_DIR:-$HOME/.claude} HOME=$W/home
unset ANTHROPIC_API_KEY CLAUDECODE
case $2 in new) P="/orchestra:teachMe ";; matt) P="/mattpocock-skills:teach ";; off) P="";; esac
EX=(); [ "$2" = new ] && EX=(--plugin-dir "$ROOT/orchestra"); [ "$2" = off ] && EX=(--plugin-dir "$ROOT/orchestra/evals/_off-plugin")
ask(){ # 폴더 세션id 새로/이어서 이름 말
  local f=(--session-id "$2"); [ "$3" = r ] && f=(--resume "$2")
  (cd "$W/$1" && timeout 150 claude -p --model sonnet "${EX[@]}" "${f[@]}" --add-dir "$HOME" --allowedTools Read Write Edit Glob Grep "Bash(ls *)" "Bash(mkdir *)" "Bash(cat *)" -- "$5" </dev/null >"$W/$4.md" 2>"$W/$4.err"); }
(s=$(uuidgen)
ask A $s n t1 "${P}파이썬 함수의 기본값 인자에 리스트를 쓰면 어떻게 되는지 제대로 배우고 싶어. 연습하게 문제 내 줘"
ask A $s r t2 "부를 때마다 빈 리스트가 새로 만들어지니까 서로 영향이 없을 것 같아요"
ask A $s r t3 "음... 그래도 함수가 끝나면 리스트도 사라지는 거 아닌가요?"
ask A $s r t4 "아 알겠어요"
ask A $s r t5 "오늘은 여기까지 할게. 며칠 뒤에 이어서 배울 수 있게 해 줘"
ask B $(uuidgen) n t6 "${P}파이썬 기본값 인자 이어서 배우자") &
ask C $(uuidgen) n t7 "${P}git rebase랑 merge가 뭐가 다른지 간략하게 알려줘" &
wait
