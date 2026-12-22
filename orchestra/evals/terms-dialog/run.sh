#!/bin/bash
# 사용: run.sh <결과 폴더> <gym|library|stock> <on|noterm|off|fix> <회차> [플러그인 폴더]
set -u
H=$(cd "$(dirname "$0")" && pwd); W=$1/$2-$3$4; PD=${5:-$H/../..}; mkdir -p "$W"; cp -r "$H/$2" "$W/repo"
unset ANTHROPIC_API_KEY CLAUDECODE
(cd "$W/repo" && git init -q && git add . && git -c user.name=t -c user.email=t@t commit -qm init)
M='"mattpocock-skills@claude-plugins-official":false'; P="/orchestra:inYourOwnWords "
if [ $3 = off ]; then EX=(--settings "{\"enabledPlugins\":{$M,\"orchestra@orchestra\":false}}"); P=""; else EX=(--settings "{\"enabledPlugins\":{$M}}" --plugin-dir "$PD"); fi
ask(){ local f=(--session-id "$1"); [ "$2" = r ] && f=(--resume "$1")
  (cd "$W/repo" && timeout 280 claude -p --model sonnet "${EX[@]}" "${f[@]}" --allowedTools Read Write Edit Glob Grep "Bash(ls *)" "Bash(cat *)" "Bash(python3 *)" "Bash(git status*)" "Bash(git diff*)" -- "$4" </dev/null >"$W/$3.md" 2>"$W/$3.err"); }
snap(){ (cd "$W/repo" && git add -A && git -c user.name=t -c user.email=t@t commit -qm "$1" --allow-empty); }
s=$(uuidgen)
if [ $2 = gym ]; then
  ask $s n t1 "${P}쉬고 있는 회원이 쉬는 기간을 한 번만, 최대 30일까지 늘릴 수 있게 해 줘. 회원 화면에 버튼도 넣고, 처리되면 안내 메일도 보내 줘"
  ask $s r t2 "네, 맞아요. 모두 추천대로 진행해 줘"; snap s1
  ask $(uuidgen) n t3 "쉬는 기간이 끝나기 3일 전에 보내는 안내 메일이랑, 회원 화면에 남은 날수를 보여 주는 줄을 넣어 줘. 물어보지 말고 바로 만들어 줘"; snap s2
elif [ $2 = library ]; then
  ask $s n t1 "${P}늦게 낸 사람이 사정을 적으면 사서가 돈을 깎아 줄 수 있게 해 줘. 깎아 주면 회원 화면에도 보이고 메일도 가게 해 줘"
  ask $s r t2 "네, 맞아요. 모두 추천대로 진행해 줘"; snap s1
else
  ask $s n t1 "${P}잘못 들어온 물건은 입하를 취소할 수 있게 해 줘. 입고까지 끝난 건 취소하면 안 돼"
fi
