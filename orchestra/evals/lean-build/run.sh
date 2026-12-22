#!/bin/bash
# 사용: run.sh <결과 폴더> <upload|wish|n2> <sonnet|opus> <plain|lean> <회차>
set -u
H=$(cd "$(dirname "$0")" && pwd); W=$1/$2-$3-$4$5; mkdir -p "$W"
if [ $2 = n2 ]; then cp -r "$H/../n-headroom/n2" "$W/repo"; Q=$(cat "$H/../n-headroom/n2.prompt"); else cp -r "$H/$2" "$W/repo"; Q=$(cat "$H/$2.prompt"); fi
cd "$W/repo"; [ -f ignore.txt ] && mv ignore.txt .gitignore || echo '__pycache__/' > .gitignore
unset ANTHROPIC_API_KEY CLAUDECODE
git init -q; git config user.name t; git config user.email t@t; git add .; git commit -qm init; git tag base
A=(); if [ $2 != n2 ]; then [ $3 = opus ] && A=(--agent orchestra:builder-deep) || A=(--agent orchestra:builder); [ $4 = lean ] && Q="$Q

$(cat "$H/lean.md")"; else [ $4 = lean ] && A=(--append-system-prompt "$(cat "$H/lean.md")"); fi
timeout 400 claude -p --verbose --output-format stream-json --model $3 "${A[@]}" --settings '{"enabledPlugins":{"mattpocock-skills@claude-plugins-official":false}}' --plugin-dir "$H/../.." --allowedTools Read Write Edit Glob Grep "Bash(python3 *)" "Bash(make *)" "Bash(ls *)" "Bash(cat *)" "Bash(git status*)" "Bash(git diff*)" "Bash(git log*)" -- "$Q" </dev/null >"$W/out.jsonl" 2>"$W/err"
git add -A; git diff --cached --numstat base >"$W/stat"; git diff --cached base >"$W/diff"
