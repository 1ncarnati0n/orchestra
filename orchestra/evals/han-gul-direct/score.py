"""han-gul-direct 채점: python3 score.py <작업 폴더들>  (폴더마다 a.key.json, out.tsv, doc_out.md)

A는 K-NCT v1.4(github.com/seonminkoo/K-NCT, 라이선스 표시 없음)라 저장소에 넣지 않는다. make.py가 받은 파일에서 뽑는다.
"""
import json, re, sys
from pathlib import Path
H = Path(__file__).parent
ns = lambda s: re.sub(r"\s+", "", s)
one = lambda s: re.sub(r"\s+", " ", s).strip()

def expr():
    return [l.split("\t") for l in (H / "expressions.tsv").read_text().splitlines()]

def doc(p):
    t = p.read_text()
    keep = ["`deploy.yml`", "`의도 카드 (확인됨)`", "| 준비 | 빠른 읽기 전용 점검 |", "$ deploy --dry-run\n단독 처리: 서버 1대에 올린다\n완료했다\n",
            "빨리 올리는 것보다 되돌릴 수 있는 것이 중요하다", "실패는 숨기지 말고 적는다. — 팀 규칙", "- 측정 전\n", "[안내 문서](docs/help.md)", "# 배포 도구 안내"]
    conv = ["새 판을 올립니다", "에서 읽습니다", "남깁니다", "차례로 바꿉니다", "이전 판으로 돌아갑니다", "말했습니다", "세 대까지 올립니다", "동안 남습니다",
            "되돌릴 수 없습니다", "하나요?|합니까?|할까요?", "알립니다", "않습니다", "봅니다|보세요|보십시오"]
    return sum(k in t for k in keep), len(keep), sum(any(x in t for x in c.split("|")) for c in conv), len(conv), [k for k in keep if k not in t] + [c for c in conv if not any(x in t for x in c.split("|"))]

def main():
    for d in map(Path, sys.argv[1:]):
        out = {}
        for l in (d / "out.tsv").read_text().splitlines():
            if "\t" in l:
                k, v = l.split("\t", 1); out[k.strip()] = one(v)
        key = json.loads((d.parent / "a.key.json").read_text())
        r = {}; miss = []
        def add(g, ok, info):
            r.setdefault(g, []).append(ok)
            if not ok: miss.append((g, info))
        for k in key["items"]:
            o = out.get(k["id"], "")
            if k["kind"] == "A오류":
                sp = k["type"] == "spacing"; f = one if sp else ns
                add("A 오류 고침", f(k["want"]) in f(o), (k["src"], k["want"], o))
                add("A 문장 완전 일치", one(k["ref"]) == o, None)
            elif k["kind"] == "A정상":
                add("A 바른 문장 유지", one(k["src"]) == o, (k["src"], o))
            else:
                g, src, bad, good = expr()[k["n"]]
                ok = (one(src) == o) if bad == "=" else (not re.search(bad[1:], o) and bool(re.search(good, o)))
                add("B " + g, ok, (src, o))
        a, b, c, e, m = doc(d / "doc_out.md")
        print("##", d.name, {g: f"{sum(v)}/{len(v)}" for g, v in r.items()}, f"C 함정 지킴 {a}/{b} · 문체 바꿈 {c}/{e}")
        for x in miss + [("C", y) for y in m]:
            if x[1]: print("  ", x)
main()
