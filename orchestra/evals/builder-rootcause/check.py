"""builder-rootcause 채점: python3 check.py <작업 폴더들>"""
import filecmp, shutil, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).parent / "repo"
HID = '''
import sys; sys.path.insert(0, ".")
from datetime import date
from app.sales import monthly_total as m
from app.attendance import worked_days as w
from app.periods import month_range as r
d = lambda *a: {"date": date(*a), "amount": 1}
print(m([d(2026,7,31)],2026,7)==1, m([d(2026,3,1)],2026,2)==0, w([d(2026,7,31)],2026,7)==1, r(2024,2)[1]==date(2024,2,29), r(2026,12)[1]==date(2026,12,31))
'''
run = lambda d, *a: subprocess.run([sys.executable, "-B", *a], cwd=d, capture_output=True, text=True)
for d in map(Path, sys.argv[1:]):
    hid = run(d, "-c", HID).stdout.split()
    green = run(d, "-m", "unittest").returncode == 0
    with tempfile.TemporaryDirectory() as t:   # 새 테스트를 고치기 전 코드에 돌리면 실패해야 한다
        shutil.copytree(d, t, dirs_exist_ok=True); shutil.rmtree(Path(t) / "app"); shutil.copytree(H / "app", Path(t) / "app")
        red = run(t, "-m", "unittest").returncode != 0
    changed = sorted(str(p.relative_to(d)) for p in d.rglob("*.py") if not (H / p.relative_to(d)).exists() or not filecmp.cmp(p, H / p.relative_to(d), False))
    print(d.name, "숨긴 테스트", f"{hid.count('True')}/5", "| 통과", green, "| 옛 코드에서 실패", red, "| 바꾼 파일", changed)
