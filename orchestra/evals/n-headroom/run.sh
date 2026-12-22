#!/bin/bash
# 사용: run.sh <결과 폴더> <n1|n1b|n2|n4> <sonnet|opus> <이름> [플러그인 폴더]
set -u
H=$(cd "$(dirname "$0")" && pwd); W=$1/$2-$3-$4; PD=${5:-$H/../..}; mkdir -p "$W"; cp -r "$H/${2%b}" "$W/repo"; cd "$W/repo"
[ -f ignore.txt ] && mv ignore.txt .gitignore || echo '__pycache__/' > .gitignore
unset ANTHROPIC_API_KEY CLAUDECODE
git init -q; git config user.name t; git config user.email t@t; git add .; git commit -qm init; git tag base
A=(); if [ ${2%b} = n1 ]; then [ $3 = opus ] && A=(--agent orchestra:builder-deep) || A=(--agent orchestra:builder); fi
S='{"enabledPlugins":{"mattpocock-skills@claude-plugins-official":false}}'
timeout 400 claude -p --verbose --output-format stream-json --model $3 "${A[@]}" --settings "$S" --plugin-dir "$PD" --allowedTools Read Write Edit Glob Grep "Bash(python3 *)" "Bash(make *)" "Bash(ls *)" "Bash(cat *)" "Bash(git status*)" "Bash(git diff*)" "Bash(git log*)" -- "$(cat "$H/$2.prompt")" </dev/null >"$W/out.jsonl" 2>"$W/err"
git add -A; git diff --cached --stat base >"$W/stat"; git diff --cached base >"$W/diff"
