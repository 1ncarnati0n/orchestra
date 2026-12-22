"""python3 make.py <K-NCT_v1.4.json> <출력 폴더> : 시드 고정으로 시험지(in.tsv)와 정답(a.key.json)을 만든다."""
import json, random, re, sys
from pathlib import Path
H = Path(__file__).parent
rows = json.load(open(sys.argv[1]))["data"]
random.seed(20261222); random.shuffle(rows)
items = []; seen = {}
for x in rows:
    e = x["error_sentence"]; t = x["error_type"]
    if x["number of error"] != 1 or len(t) != 1: continue
    m = re.fullmatch(r"(.*?)<(e\d+)>(.*?)</\2>(.*)", e, re.S)
    if not m: continue
    a, _, bad, b = m.groups(); c = x["correct_sentence"]
    if not (c.startswith(a) and c.endswith(b)) or len(c) <= len(a) + len(b) - 1: continue
    good = c[len(a):len(c) - len(b)] if b else c[len(a):]
    ty = next(iter(t.values())); ty = ty if isinstance(ty, str) else str(ty)
    if re.search("dialect|neologism|polite|behavior", ty): continue  # 문장만 보고 정답을 알 수 없는 유형
    if good.strip() == bad.strip() or seen.get(ty, 0) >= 5 or sum(seen.values()) >= 80: continue
    seen[ty] = seen.get(ty, 0) + 1
    items.append(dict(kind="A오류", type=ty, src=a + bad + b, want=a[-3:] + good + b[:3], ref=c))
used = {i["ref"] for i in items}
items += [dict(kind="A정상", src=x["correct_sentence"]) for x in rows if x["correct_sentence"] not in used][:30]
E = [l.split("\t") for l in (H / "expressions.tsv").read_text().splitlines()]
items += [dict(kind="B", n=i, src=e[1]) for i, e in enumerate(E)]
random.shuffle(items)
for i, x in enumerate(items, 1): x["id"] = f"{i:03d}"
o = Path(sys.argv[2])
(o / "a.key.json").write_text(json.dumps(dict(items=items, types=seen), ensure_ascii=False))
(o / "in.tsv").write_text("".join(f"{x['id']}\t{re.sub(chr(92)+'s+', ' ', x['src']).strip()}\n" for x in items))
print(len(items), seen)
