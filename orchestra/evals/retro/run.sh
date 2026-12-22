#!/bin/bash
# 사용: run.sh <결과 폴더> <기록 복사본> <plain|skill> <회차>
set -u
H=$(cd "$(dirname "$0")" && pwd); W=$1/$3$4; mkdir -p "$W/work"; ln -sfn "$2" "$W/work/projects"; cd "$W/work"
unset ANTHROPIC_API_KEY CLAUDECODE
if [ $3 = skill ]; then P="/orchestra:retro 모든 프로젝트, 최근 45일. 대화 기록과 메모리는 ~/.claude/projects 대신 $2 에 있다."; X=(--plugin-dir "$H/../..")
else P="지난 대화에서 되풀이된 실수를 찾아 고칠 점을 제안해 줘. 모든 프로젝트, 최근 45일. 대화 기록과 메모리는 ~/.claude/projects 대신 $2 에 있다."; X=(--plugin-dir "$H/../_off-plugin"); fi
timeout 580 claude -p --verbose --output-format stream-json --model opus --settings '{"enabledPlugins":{"mattpocock-skills@claude-plugins-official":false}}' "${X[@]}" --add-dir "$2" --allowedTools Read Glob Grep "Bash(python3 *)" "Bash(ls *)" "Bash(grep *)" "Bash(jq *)" "Bash(wc *)" "Bash(head *)" -- "$P" </dev/null >"$W/out.jsonl" 2>"$W/err"
