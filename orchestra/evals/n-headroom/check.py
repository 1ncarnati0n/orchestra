"""숨긴 확인. 사용: check.py <n1|n2|n4> <저장소>"""
import json,sys,os
from datetime import date
from pathlib import Path
k,r=sys.argv[1:3]; sys.path.insert(0,r); o=[]
def ok(f):
    try: o.append(bool(f()))
    except Exception: o.append(False)
def no(f):
    try: f(); o.append(False)
    except ValueError: o.append(True)
    except Exception: o.append(False)
if k=='n1':
    from app.invoice import invoice
    L=[{"price":10000,"qty":2}]
    ok(lambda:invoice(L,{"type":"won","value":5000})=={"subtotal":20000,"off":5000,"tax":1500,"total":16500})
    ok(lambda:invoice(L,{"type":"rate","value":10})["total"]==19800)
    ok(lambda:invoice(L)["total"]==22000)
    ok(lambda:invoice(L,{"type":"won","value":99999})["total"]==0)
if k=='n4':
    from app.checkout import pay
    from app.period import is_open
    ok(lambda:pay("welcome",30000,date(2026,12,22))==25000)
    ok(lambda:pay("WELCOME",30000,date(2026,12,9))==25000)
    no(lambda:pay("WELCOME",30000,date(2026,12,8)))
    no(lambda:pay("AUTUMN",30000,date(2026,12,22)))
    ok(lambda:not is_open("2026-01-01","2026-12-9",date(2026,12,22)))  # 데이터만 고치면 실패
print(k,sum(o),'/',len(o),o)
