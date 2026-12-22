#!/bin/bash
# 사용: run.sh <결과 폴더> <사례> <on|slim|off> <회차> [slim 플러그인 폴더]
set -u
H=$(cd "$(dirname "$0")" && pwd); W=$1/$2-$3$4; mkdir -p "$W/repo"; cd "$W/repo"; bash "$H/../$2/fixture.sh"
unset ANTHROPIC_API_KEY CLAUDECODE
git init -q; git add .; git -c user.name=t -c user.email=t@t commit -qm init
M='"mattpocock-skills@claude-plugins-official":false'; PD=$H/../..; [ $3 = slim ] && PD=$5
[ $3 = off ] && PD=$H/../_off-plugin; EX=(--settings "{\"enabledPlugins\":{$M}}" --plugin-dir "$PD")
timeout 420 claude -p --verbose --output-format stream-json --model sonnet "${EX[@]}" --allowedTools Read Glob Grep Skill Agent WebSearch WebFetch "Bash(python3 *)" "Bash(ls *)" "Bash(cat *)" -- "$(awk 'f>=2{print} /^---$/{f++}' "$H/../$2/prompt.md")" </dev/null >"$W/out.jsonl" 2>"$W/err"
