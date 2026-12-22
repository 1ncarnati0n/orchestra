#!/bin/bash
# 사용: run.sh <결과 폴더> <amounts|retry> <sonnet|opus> <회차>
set -u
H=$(cd "$(dirname "$0")" && pwd); W=$1/$2-$3$4; mkdir -p "$W"; cp -r "$H/$2" "$W/repo"; cd "$W/repo"; echo '__pycache__/' > .gitignore
unset ANTHROPIC_API_KEY CLAUDECODE
git init -q; git config user.name t; git config user.email t@t; git add .; git commit -qm init; git tag base
[ $3 = opus ] && G=builder-deep || G=builder
timeout 400 claude -p --verbose --output-format stream-json --model $3 --agent orchestra:$G --settings '{"enabledPlugins":{"mattpocock-skills@claude-plugins-official":false}}' --plugin-dir "$H/../.." --allowedTools Read Write Edit Glob Grep "Bash(python3 *)" "Bash(node *)" "Bash(npm test*)" "Bash(ls *)" "Bash(cat *)" "Bash(git status*)" "Bash(git diff*)" "Bash(git log*)" -- "$(cat "$H/$2.prompt")" </dev/null >"$W/out.jsonl" 2>"$W/err"
git add -A; git diff --cached base >"$W/diff"
