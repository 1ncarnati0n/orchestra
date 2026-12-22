"""이오덕 보완 규칙 채점: python3 score_ioduk.py <작업 폴더들>. 시험지는 --make <폴더>로 만든다."""
import random, re, sys
from pathlib import Path
R = [l.split("\t") for l in (Path(__file__).parent / "ioduk.tsv").read_text().splitlines()]
random.Random(7).shuffle(R)
one = lambda s: re.sub(r"\s+", " ", s).strip()
if sys.argv[1] == "--make":
    for d in map(Path, sys.argv[2:]):
        d.mkdir(parents=True, exist_ok=True)
        (d / "in.tsv").write_text("".join(f"{i:02}\t{r[1]}\n" for i, r in enumerate(R, 1)))
    sys.exit()
for d in map(Path, sys.argv[1:]):
    out = dict(l.split("\t", 1) for l in (d / "out.tsv").read_text().splitlines() if "\t" in l)
    n = {"고침": 0, "그대로": 0}; miss = []
    for i, (g, s, c) in enumerate(R, 1):
        v = one(out.get(f"{i:02}", ""))
        ok = v == one(s) if c == "=" else bool(v) and c[1:] not in v
        n[g] += ok
        if not ok: miss.append(f"   {g}: {s} → {v}")
        elif g == "고침": miss.append(f"   ok  {v}")
    print(f"## {d.name} 고침 {n['고침']}/15 · 그대로 {n['그대로']}/15"); print("\n".join(miss))
