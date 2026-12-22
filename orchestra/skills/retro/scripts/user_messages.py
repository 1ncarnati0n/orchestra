#!/usr/bin/env python3
"""Claude Code 대화 기록에서 사용자가 직접 한 말과 되풀이된 도구 오류를 뽑는다. 읽기만 하고, 결과 파일 하나만 쓴다."""
import argparse, glob, json, os, re, tempfile
from datetime import datetime, timedelta, timezone

TAGS = re.compile(r"<(system-reminder|local-command[\w-]*|command-[\w-]+|task-notification|ide_\w+)>.*?</\1>", re.S)
NOT_USER = ("<", "This session is being continued", "[Request interrupted", "[Orca", "Orca:", "────",
            "You are working inside", "Caveat:", "Claude Code restarted")
TEMP = re.compile(r"^-(tmp|private-tmp|var-folders)|claude-jobs")


def text_of(content):
    if isinstance(content, str):
        return content
    if any(x.get("type") == "tool_result" for x in content):
        return ""
    return " ".join(x.get("text", "") for x in content if x.get("type") == "text")


def signature(result, command):
    """같은 오류끼리 묶이도록 경로와 숫자를 지운 한 줄."""
    text = result if isinstance(result, str) else " ".join(x.get("text", "") for x in result or [])
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    if not lines or "doesn't want to proceed" in text or "Permission for this" in text:
        return ""
    line = next((x for x in lines if re.search(r"rror\b|not found|No such|cannot|failed", x)), "")
    if not line:  # 설명 없이 끝난 명령은 종료 코드와 명령 이름으로 묶는다
        if lines[0].startswith("Exit code") and len(lines) == 1:
            return f'{lines[0]} (말없이 끝남){" pkill" if "pkill" in command else ""}'
        return ""
    return re.sub(r"\d+", "N", re.sub(r"/[\w./@-]+", "<path>", line))[:110]


def note_errors(record, name_of, session, errors):
    for x in record.get("message", {}).get("content") or []:
        if not isinstance(x, dict):
            continue
        if x.get("type") == "tool_use":
            name_of[x["id"]] = x["input"].get("command") or x["name"]
        elif x.get("type") == "tool_result" and x.get("is_error"):
            command = name_of.get(x.get("tool_use_id"), "")
            sig = signature(x.get("content"), command)
            if sig:
                errors.setdefault(sig, []).append((session, record.get("timestamp", "")[:10], command[:90]))


def messages(root, days, project, errors):
    since = (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()
    seen = set()
    for path in sorted(glob.glob(os.path.join(root, "*", "*.jsonl"))):
        name = os.path.basename(os.path.dirname(path))
        if TEMP.search(name) or (project and project.lower() not in name.lower()):
            continue
        before, name_of = "", {}
        with open(path, errors="replace") as f:
            for line in f:
                # 큰 줄(도구 결과)은 오류일 때만 푼다
                if len(line) > 20000 and '"is_error":true' not in line and '"type":"tool_result"' in line:
                    continue
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if r.get("isSidechain") or r.get("isMeta") or r.get("isCompactSummary"):
                    continue
                uid = r.get("uuid", "")
                if r.get("timestamp", "") >= since and uid not in seen:
                    note_errors(r, name_of, os.path.basename(path)[:8], errors)
                if r.get("type") == "assistant":
                    seen.add(uid)
                    t = text_of(r["message"].get("content") or "")
                    before = t.strip() or before
                if r.get("type") != "user" or r.get("promptSource") == "suggestion_accepted":
                    continue
                said = TAGS.sub("", text_of(r["message"]["content"])).strip()
                when = r.get("timestamp", "")
                if not said or said.startswith(NOT_USER) or when < since or uid in seen:
                    continue
                seen.add(uid)
                yield {"id": uid[:8], "session": os.path.basename(path)[:8], "project": name,
                       "when": when[:10], "said": " ".join(said.split()), "before": before[-900:]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
    p.add_argument("--days", type=int, default=30)
    p.add_argument("--project", default="")
    p.add_argument("--show", nargs="+", metavar="ID", help="이 말과 바로 앞 Claude의 답을 보여 준다 (--file과 함께)")
    p.add_argument("--file", help="앞서 만든 결과 파일")
    a = p.parse_args()
    if a.show:
        if not a.file:
            p.error("--show에는 --file <앞서 만든 결과 파일>이 필요합니다")
        with open(a.file + ".json") as f:
            for m in json.load(f):
                if m["id"] in a.show:
                    print(f'== {m["id"]} {m["when"]} {m["project"]}\n[Claude] …{m["before"]}\n[사용자] {m["said"][:900]}\n')
        return
    errors = {}
    got = sorted(messages(a.root, a.days, a.project, errors), key=lambda m: (m["when"], m["session"]))
    fd, out = tempfile.mkstemp(prefix="retro-", suffix=".txt")
    last = None
    with os.fdopen(fd, "w") as w:
        for m in got:
            if m["session"] != last:
                w.write(f'\n## {m["session"]} {m["project"]}\n')
                last = m["session"]
            w.write(f'{m["when"][5:]} {m["id"]} {m["said"][:240]}\n')
        w.write("\n## 되풀이된 도구 오류 (3개 세션 이상)\n")
        many = [(len({s for s, *_ in v}), len(v), k, v) for k, v in errors.items()]
        for sessions, times, sig, v in sorted((m for m in many if m[0] >= 3), reverse=True):
            w.write(f"{sessions}개 세션 {times}번 (마지막 {max(d for _, d, _ in v)}) {sig} | 예: {' '.join(v[-1][2].split())}\n")
    with open(os.open(out + ".json", os.O_WRONLY | os.O_CREAT, 0o600), "w") as w:
        json.dump(got, w, ensure_ascii=False)
    print(f'{out}\n말 {len(got)}개 · 세션 {len({m["session"] for m in got})}개 · 프로젝트 {len({m["project"] for m in got})}개 · {os.path.getsize(out) // 1000}KB')


if __name__ == "__main__":
    main()
