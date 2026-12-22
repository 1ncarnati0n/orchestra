"""Smoke-test the local marketplace without changing the user's Codex home."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def request(server, number, method, **params):
    message = dict(id=number, method=method, params=params)
    print(json.dumps(message), file=server.stdin, flush=True)
    for line in server.stdout:
        reply = json.loads(line)
        if reply.get("id") == number:
            if "error" in reply:
                raise RuntimeError(reply["error"])
            return reply["result"]
    raise RuntimeError(f"Server closed during {method}")


def check(home):
    env = dict(os.environ, CODEX_HOME=home)

    def install(*args):
        return subprocess.check_output(
            ["codex", "plugin", *args, "--json"], env=env, cwd=ROOT
        )

    install("marketplace", "add", str(ROOT))
    plugin = json.loads(install("add", "orchestra@orchestra"))
    root = Path(plugin["installedPath"])
    claude = json.loads((root / ".claude-plugin/plugin.json").read_text())
    assert plugin["version"] == claude["version"]
    expected = {"cue", "han-gul", "in-your-own-words", "to-me-my-agents",
                "teach-me", "handoff"}
    for name in expected:
        skill = root / "codex-skills" / name / "SKILL.md"
        links = re.findall(r"\]\(([^)]+)\)", skill.read_text())
        assert len(links) == 2 and all((skill.parent / link).is_file() for link in links)

    with subprocess.Popen(
        ["codex", "app-server"], env=env, cwd=ROOT, text=True,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    ) as server:
        try:
            request(server, 0, "initialize", clientInfo=dict(name="test", version="1"),
                    capabilities=dict(experimentalApi=True))
            skills = request(server, 1, "skills/list", cwds=[str(ROOT)])["data"][0]
            names = {s["name"] for s in skills["skills"] if s["name"].startswith("orchestra:")}
            assert names == {"orchestra:" + name for name in expected}, names
            hooks = request(server, 2, "hooks/list", cwds=[str(ROOT)])["data"][0]
            assert not any("orchestra@orchestra" in h["key"] for h in hooks["hooks"])
            print("OK", *sorted(names))
        finally:
            server.terminate()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        check(home)
