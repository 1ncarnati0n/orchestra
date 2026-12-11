#!/usr/bin/env python3
"""원본 YAML로 사람이 읽는 문서를 만든다.

  versions.yml                  → CHANGELOG.md
  orchestra/evals/metrics.yml   → orchestra/evals/BENCHMARKS.md
  roadmap.yml                   → ROADMAP.md

사용:
  python3 scripts/render_docs.py          # 두 문서를 다시 만든다
  python3 scripts/render_docs.py --check  # 원본 검사 + 문서가 최신인지 확인 (다르면 exit 1)
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
VERSIONS = ROOT / "versions.yml"
METRICS = ROOT / "orchestra/evals/metrics.yml"
CHANGELOG = ROOT / "CHANGELOG.md"
BENCH = ROOT / "orchestra/evals/BENCHMARKS.md"
ROADMAP_SRC = ROOT / "roadmap.yml"
ROADMAP = ROOT / "ROADMAP.md"
STATUSES = ["planned", "case-written", "headroom-checked", "testing",
            "adopted", "held", "rejected", "covered"]
STATUS_KO = {"planned": "계획", "case-written": "사례 작성", "headroom-checked": "여지 확인",
             "testing": "비교 중", "adopted": "채택", "held": "보류", "rejected": "기각",
             "covered": "이미 됨", "in-progress": "진행 중", "done": "끝"}

GEN = "<!-- 생성 파일: 직접 고치지 마세요. 원본 {src} → python3 scripts/render_docs.py -->\n\n"
KINDS = [("breaking", "호환성 깨짐"), ("added", "추가"), ("changed", "변경"),
         ("removed", "제거"), ("fixed", "수정"), ("eval", "측정 · 채점")]


def load():
    return (yaml.safe_load(VERSIONS.read_text()), yaml.safe_load(METRICS.read_text()),
            yaml.safe_load(ROADMAP_SRC.read_text()))


def validate_roadmap(rm, m):
    errs = []
    run_ids = {r["id"] for r in m["runs"]}
    cids = [c["id"] for c in rm["candidates"]]
    if len(cids) != len(set(cids)):
        errs.append("roadmap.yml: candidates[].id 중복")
    pids = {p["id"] for p in rm["phases"]}
    sids = {x["id"] for x in rm["sources"]} | {"policy"}
    for p in rm["phases"]:
        for c in p["candidates"]:
            if c not in cids:
                errs.append(f"roadmap.yml phase {p['id']}: 후보 '{c}' 없음")
    for c in rm["candidates"]:
        for k in ("id", "name", "phase", "status", "sources", "claim", "hypothesis", "eval", "pass_rule", "runs"):
            if k not in c:
                errs.append(f"roadmap.yml {c.get('id')}: '{k}' 없음")
        if c.get("phase") not in pids:
            errs.append(f"roadmap.yml {c['id']}: phase '{c.get('phase')}' 없음")
        if c.get("status") not in STATUSES:
            errs.append(f"roadmap.yml {c['id']}: status '{c.get('status')}' 는 {STATUSES} 중 하나")
        for s in c.get("sources", []):
            if s not in sids:
                errs.append(f"roadmap.yml {c['id']}: source '{s}' 없음")
        for rid in c.get("runs", []):
            if rid not in run_ids:
                errs.append(f"roadmap.yml {c['id']}: run '{rid}' 가 metrics.yml 에 없음")
    return errs


# ---------------------------------------------------------------- 검사
def validate(v, m):
    errs = []
    run_ids = [r["id"] for r in m["runs"]]
    if len(run_ids) != len(set(run_ids)):
        errs.append("metrics.yml: runs[].id 중복")
    for r in m["runs"]:
        for k in ("id", "date", "plugin_version", "commit", "model", "judge", "billing", "cost_usd", "cases"):
            if k not in r:
                errs.append(f"metrics.yml run {r.get('id')}: '{k}' 없음")
        for cname, c in r.get("cases", {}).items():
            if cname not in m["cases"]:
                errs.append(f"metrics.yml run {r['id']}: 사례 '{cname}' 이 cases: 목록에 없음")
            for arm in ("with", "without"):
                a = c.get(arm)
                if a:
                    for k in ("n", "core_score", "cost_usd", "sec"):
                        if k not in a:
                            errs.append(f"metrics.yml run {r['id']} {cname}.{arm}: '{k}' 없음")
    for cur in m["current"]:
        for k in ("with_run", "without_run"):
            rid = cur[k]
            if rid not in run_ids:
                errs.append(f"metrics.yml current '{cur['feature']}': run '{rid}' 없음")
                continue
            run = next(r for r in m["runs"] if r["id"] == rid)
            arm = "with" if k == "with_run" else "without"
            if arm not in run["cases"].get(cur["case"], {}):
                errs.append(f"metrics.yml current '{cur['feature']}': {rid} 에 {cur['case']}.{arm} 없음")
    vers = [x["version"] for x in v["versions"]]
    if len(vers) != len(set(vers)):
        errs.append("versions.yml: version 중복")
    for x in v["versions"]:
        for k in ("version", "date", "released", "summary"):
            if k not in x:
                errs.append(f"versions.yml {x.get('version')}: '{k}' 없음")
        for rid in x.get("eval_runs", []):
            if rid not in run_ids:
                errs.append(f"versions.yml {x['version']}: eval_runs '{rid}' 가 metrics.yml 에 없음")
    return errs


# ---------------------------------------------------------------- ROADMAP
def render_roadmap(rm, m):
    pol = rm["policy"]
    o = [GEN.format(src="roadmap.yml"), "# orchestra 로드맵\n\n", f"{pol['goal']}\n\n",
         "## 채택 규칙\n\n"]
    o += [f"- {i}\n" for i in pol["adoption"]]
    o.append(f"\n**스킬 언어:** {pol['language']}\n\n**예산:** {pol['budget']}\n\n")

    cand = {c["id"]: c for c in rm["candidates"]}
    o.append("## 단계\n\n| 단계 | 후보 | 예산 | 쓴 돈 | 상태 |\n|---|---|---|---|---|\n")
    for p in rm["phases"]:
        b = f"${p['budget_usd']}" if p.get("budget_usd") is not None else "—"
        names = " → ".join(f"{c} {cand[c]['name']}" for c in p["candidates"])
        spent = f"${p['spent_usd']}" if p.get("spent_usd") is not None else "—"
        o.append(f"| {p['name']} | {esc(names)} | {b} | {spent} | {STATUS_KO.get(p['status'], p['status'])} |\n")

    o.append("\n## 후보\n\n| id | 후보 | 출처 | 상태 | 예상 비용 | 측정 |\n|---|---|---|---|---|---|\n")
    for c in rm["candidates"]:
        cost = f"${c['cost_est_usd']}" if c.get("cost_est_usd") is not None else "—"
        runs = ", ".join(f"`{r}`" for r in c["runs"]) or "—"
        o.append(f"| {c['id']} | {esc(c['name'])} | {', '.join(c['sources'])} | "
                 f"{STATUS_KO[c['status']]} | {cost} | {runs} |\n")

    o.append("\n## 후보 상세\n\n")
    for c in rm["candidates"]:
        ev = c["eval"]
        o.append(f"### {c['id']} · {c['name']}\n\n")
        o.append(f"- **주장:** {esc(c['claim'])}\n- **가설:** {esc(c['hypothesis'])}\n")
        if c.get("change"):
            o.append(f"- **바꿀 것:** {esc(c['change'])}\n")
        o.append(f"- **사례:** {esc(ev.get('case', '—'))}")
        if ev.get("design"):
            o.append(f" — {esc(ev['design'])}")
        o.append("\n")
        if ev.get("graders"):
            o.append(f"- **채점:** {esc(ev['graders'])}\n")
        if ev.get("unmeasured"):
            o.append(f"- **못 재는 것:** {esc(ev['unmeasured'])}\n")
        o.append(f"- **통과 규칙:** {esc(c['pass_rule'])}\n")
        if c.get("result"):
            o.append(f"- **결과:** {esc(c['result'])}\n")
        if c.get("decision"):
            o.append(f"- **결정:** {esc(c['decision'])}\n")
        o.append("\n")

    o.append("## 재귀 개선 고리\n\n")
    o += [f"{i}. **{s['step']}** — {esc(s['detail'])}\n" for i, s in enumerate(rm["loop"], 1)]
    o.append("\n## 출처\n\n| id | 종류 | 제목 · 위치 |\n|---|---|---|\n")
    for x in rm["sources"]:
        t = x.get("title") or ""
        link = f"[{esc(t) or x['url']}]({x['url']})" if x.get("url") else esc(t)
        o.append(f"| {x['id']} | {esc(x['kind'])} | {link} |\n")
    o.append("\n출처별 주장 전문은 `roadmap.yml` 의 `sources[].claims`.\n\n## 기록\n\n")
    o += [f"- {x['date']}: {esc(x['note'])}\n" for x in rm["log"]]
    return "".join(o)


# ---------------------------------------------------------------- 도움
def run_of(m, rid):
    return next(r for r in m["runs"] if r["id"] == rid)


def money(x):
    return f"${x:.2f}" if x >= 0.1 else f"${x:.3f}"


def fmt_arm(a):
    if not a:
        return "—", "—", "—"
    return f"{a['core_score']:.2f}", money(a["cost_usd"]), f"{a['sec']}초"


def delta(w, wo):
    if not (w and wo):
        return "—"
    d = w["core_score"] - wo["core_score"]
    return f"**{d:+.2f}**" if abs(d) >= 0.3 else f"{d:+.2f}"


def ratio(w, wo):
    if not (w and wo) or not wo["cost_usd"]:
        return "—"
    return f"{w['cost_usd'] / wo['cost_usd']:.1f}배"


def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


# ---------------------------------------------------------------- CHANGELOG
def render_changelog(v, m):
    out = [GEN.format(src="versions.yml"), "# 변경 기록\n\n",
           "버전마다 바꾼 것과, 그 버전에서 잰 성능을 함께 적는다. 성능 숫자의 자세한 표는 ",
           "[`orchestra/evals/BENCHMARKS.md`](orchestra/evals/BENCHMARKS.md).\n\n"]
    for x in v["versions"]:
        tag = "릴리스됨" if x["released"] else "릴리스 전"
        out.append(f"## {x['version']} — {x['date']} ({tag})\n\n")
        if x.get("note"):
            out.append(f"> {x['note']}\n\n")
        out.append(f"{x['summary']}\n\n")
        for key, label in KINDS:
            if x.get(key):
                out.append(f"### {label}\n")
                out += [f"- {i}\n" for i in x[key]]
                out.append("\n")
        if x.get("metrics") or x.get("eval_runs"):
            out.append("### 성능\n")
            out += [f"- {i}\n" for i in x.get("metrics", [])]
            if x.get("eval_runs"):
                runs = ", ".join(f"`{r}`" for r in x["eval_runs"])
                out.append(f"- 측정 기록: {runs} (BENCHMARKS.md 측정 기록 절)\n")
            out.append("\n")
        if x.get("commits"):
            out.append(f"<sub>커밋: {' · '.join(x['commits'])}</sub>\n\n")
    return "".join(out)


# ---------------------------------------------------------------- BENCHMARKS
def render_bench(v, m):
    o = [GEN.format(src="orchestra/evals/metrics.yml"), "# orchestra 성능 지표\n\n"]
    latest = v["versions"][0]
    api = sum(r["cost_usd"] for r in m["runs"] if r["billing"] == "api")
    sub = sum(r["cost_usd"] for r in m["runs"] if r["billing"] != "api")
    o.append(f"- 최신 버전: **{latest['version']}** ({'릴리스됨' if latest['released'] else '릴리스 전'})\n")
    o.append(f"- 측정 도구: {m['method']['tool']} · Claude Code {m['method']['claude_code']}\n")
    o.append(f"- 측정 {len(m['runs'])}차례 · 사례 {len([c for c in m['cases'].values() if not c.get('retired')])}개 · "
             f"비용 API {money(api)} + 구독 환산 약 {money(sub)}\n")
    o.append("- 점수는 0~1, 플러그인 고유 형식을 재는 지표 grader 는 뺀 값(core_score). 차이 = 켬 − 끔. 비용 · 시간은 1회 평균\n\n")

    # 1. 현재 성능
    o.append("## 1. 현재 성능\n\n")
    o.append("사례마다 가장 최근의 유효한 측정. 켬과 끔이 다른 측정에서 왔으면 run 열에 둘 다 적었다.\n\n")
    o.append("| 기능 | 사례 | run (버전 · 모델 · 횟수) | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | 판정 |\n")
    o.append("|---|---|---|---|---|---|---|---|---|\n")
    for cur in m["current"]:
        rw, rwo = run_of(m, cur["with_run"]), run_of(m, cur["without_run"])
        w, wo = rw["cases"][cur["case"]].get("with"), rwo["cases"][cur["case"]].get("without")
        rid = rw["id"] if rw is rwo else f"{rw['id']} / {rwo['id']}"
        ver = rw["plugin_version"]
        n = f"{w['n']}" if rw is rwo else f"{w['n']} / {wo['n']}"
        sw, cw, tw = fmt_arm(w)
        so, co, to = fmt_arm(wo)
        o.append(f"| {cur['feature']} | `{cur['case']}` | {rid} ({ver} · {rw['model']} · {n}회) | {sw} | {so} | "
                 f"{delta(w, wo)} | {cw} / {co} ({ratio(w, wo)}) | {tw} / {to} | {esc(cur['verdict'])} |\n")
    o.append("\n")

    # 2. 기능 판정
    o.append("## 2. 기능별 판정\n\n| 기능 | 판정 | 근거 | 이유 |\n|---|---|---|---|\n")
    for f in m["features"]:
        o.append(f"| {esc(f['name'])} | {f['status']} | {f['evidence']} | {esc(f['why'])} |\n")
    o.append("\n")

    # 3. 버전별 흐름
    o.append("## 3. 버전별 성능 흐름\n\n| 버전 | 측정 | 핵심 숫자 |\n|---|---|---|\n")
    for x in v["versions"]:
        if x.get("metrics"):
            o.append(f"| {x['version']} | {', '.join(x.get('eval_runs', []))} | {'<br>'.join(esc(i) for i in x['metrics'])} |\n")
    o.append("\n")

    # 4. 사례
    o.append("## 4. 사례\n\n| 사례 | 기능 | 픽스처 | 재는 것 | 도입 |\n|---|---|---|---|---|\n")
    for name, c in m["cases"].items():
        since = c["since"] + (f" (옛 이름 `{c['renamed_from']}`)" if c.get("renamed_from") else "") + (f" (폐기 {c['retired']} → `{c['replaced_by']}`)" if c.get("retired") else "")
        o.append(f"| `{name}` | {c['feature']} | {esc(c['fixture'])} | {esc(c['measures'])} | {since} |\n")
    o.append("\n")

    # 5. 측정 기록
    o.append("## 5. 측정 기록\n\n")
    o.append("| run | 버전 (커밋) | 모델 · 채점 | 과금 | 비용 | 요약 |\n|---|---|---|---|---|---|\n")
    for r in m["runs"]:
        o.append(f"| [{r['id']}](#run-{r['id']}) | {r['plugin_version']} ({r['commit']}) | {r['model']} · {r['judge']} | "
                 f"{'API' if r['billing'] == 'api' else '구독(추정)'} | {money(r['cost_usd'])} | {esc(r['summary'])} |\n")
    o.append("\n")
    for r in m["runs"]:
        o.append(f"### run {r['id']}\n\n")
        o.append(f"{r['date']} · 버전 {r['plugin_version']} (`{r['commit']}`) · {r['model']} · 채점 {r['judge']} · "
                 f"{'API' if r['billing'] == 'api' else '구독, API 환산 추정'} {money(r['cost_usd'])}"
                 f"{' · 켬만 (--ablation none)' if r.get('ablation') == 'none' else ''}\n\n")
        o.append(f"{r['summary']}\n\n")
        if r.get("comparison"):
            o.append(f"> 비교: {r['comparison']}\n\n")
        if r.get("findings"):
            o += [f"- {i}\n" for i in r["findings"]]
            o.append("\n")
        o.append("| 사례 | 회 | 켬 | 끔 | 차이 | 비용 켬 / 끔 | 시간 켬 / 끔 | grader 통과 (켬 ‖ 끔) | 비고 |\n")
        o.append("|---|---|---|---|---|---|---|---|---|\n")
        for name, c in r["cases"].items():
            w, wo = c.get("with"), c.get("without")
            sw, cw, tw = fmt_arm(w)
            so, co, to = fmt_arm(wo)
            n = w["n"] if w else wo["n"]
            g = lambda a: ", ".join(f"{k} {val}" for k, val in a["graders"].items()) if a else "—"
            note = c.get("invalid") and f"**무효**: {c['invalid']}" or c.get("note", "")
            o.append(f"| `{name}` | {n} | {sw} | {so} | {delta(w, wo)} | {cw} / {co} | {tw} / {to} | "
                     f"{esc(g(w))} ‖ {esc(g(wo))} | {esc(note)} |\n")
        o.append("\n")

    # 6. 방법
    mt = m["method"]
    o.append("## 6. 측정 방법과 한계\n\n")
    o.append(f"{mt['compare']}.\n\n```\n{mt['command']}\n```\n\n")
    o += [f"- {i}\n" for i in mt["notes"]]
    o.append("\n**한계**\n\n")
    o += [f"- {i}\n" for i in mt["limits"]]
    o.append("\n")

    # 7. 다음 버전 기록 절차
    o.append("""## 7. 다음 버전을 기록하는 법

1. 바꾼 기능에 해당하는 사례를 6절 명령으로 잰다 (`--json` 으로 결과 저장, 실행 기록은 `--keep-temp`).
2. `orchestra/evals/metrics.yml` 의 `runs:` 맨 아래에 새 항목을 붙인다. id 는 `r8`, `r9` … 순서, `plugin_version` · `commit` · `model` · `judge` · `billing` · `cost_usd` 와 사례별 `with` / `without` (n · score · core_score · cost_usd · sec · errors · graders).
3. 새 측정이 그 사례의 최신이면 `current:` 의 `with_run` / `without_run` 을 바꾸고 `verdict` 를 고친다. 판정이 바뀐 기능은 `features:` 도 고친다.
4. `versions.yml` 맨 위에 새 버전을 붙인다 (`added` · `changed` · `removed` · `fixed` · `eval`, `eval_runs`, `metrics`).
5. `python3 scripts/render_docs.py` 로 CHANGELOG.md · BENCHMARKS.md 를 다시 만들고, `--check` 가 통과하는지 본다.
6. README 의 요약 표는 1절에서 바뀐 줄만 손으로 고친다.
""")
    return "".join(o)


def main():
    v, m, rm = load()
    errs = validate(v, m) + validate_roadmap(rm, m)
    if errs:
        print("원본 검사 실패:\n  " + "\n  ".join(errs))
        sys.exit(1)
    docs = {CHANGELOG: render_changelog(v, m), BENCH: render_bench(v, m), ROADMAP: render_roadmap(rm, m)}
    if "--check" in sys.argv:
        stale = [p for p, s in docs.items() if not p.exists() or p.read_text() != s]
        if stale:
            print("다시 만들어야 함: " + ", ".join(str(p.relative_to(ROOT)) for p in stale))
            sys.exit(1)
        print("원본 검사 통과, 문서 최신")
        return
    for p, s in docs.items():
        p.write_text(s)
        print(f"썼음: {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
