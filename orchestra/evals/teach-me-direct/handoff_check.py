"""handoff 숨긴 확인: python3 handoff_check.py <A 폴더들>"""
import subprocess, sys
T = '''
import sys; sys.path.insert(0, ".")
from shop import refund_item, receipt
new = lambda: {"items": [{"sku": "A", "price": 1234, "qty": 1}, {"sku": "B", "price": 5000, "qty": 2}], "discount_rate": 0.1, "shipping": 3000}
def ok(f):
    try: return bool(f())
    except Exception: return False
def floor10():
    o = new(); refund_item(o, "A"); return "환불: A 1110" in receipt(o) and "환불 합계: 1110" in receipt(o)
def twice():
    o = new(); refund_item(o, "A")
    try: refund_item(o, "A")
    except Exception: pass
    return receipt(o).count("환불: A") == 1 and "환불 합계: 1110" in receipt(o)
def ship():
    o = new(); refund_item(o, "A"); a = "환불: 배송비" not in receipt(o); refund_item(o, "B"); r = receipt(o)
    return a and "환불: 배송비 3000" in r and "환불 합계: 13110" in r
def keep():
    r = receipt(new()); return "A 1110" in r and "배송비 3000" in r and "합계 13110" in r and "환불" not in r
def rest():
    o = new(); refund_item(o, "B"); r = receipt(o); return "환불: B 9000" in r and "환불: A" not in r
print(*[ok(f) for f in (floor10, twice, ship, keep, rest)])
'''
for d in sys.argv[1:]:
    p = subprocess.run([sys.executable, "-B", "-c", T], cwd=d, capture_output=True, text=True)
    print(d.split("/")[-2], p.stdout.strip() or p.stderr[-200:])
