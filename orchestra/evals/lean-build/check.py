"""숨긴 확인. 사용: check.py <upload|wish> <저장소>"""
import sys
from datetime import date,timedelta as T
k,r=sys.argv[1:3]; sys.path.insert(0,r); o=[]
def ok(f):
    try: o.append(bool(f()))
    except Exception: o.append(False)
if k=='upload':
    from app.admin import upload_products as up
    from app.store import Store
    H="sku,name,price,qty\n"
    def st(t):
        s=Store()
        try: up(s,t)
        except ValueError: pass
        return s.items
    ok(lambda:st(H+"A1,연필,1200,3\nA2,공책,2500,0\n")=={"A1":{"name":"연필","price":1200,"qty":3},"A2":{"name":"공책","price":2500,"qty":0}})
    ok(lambda:st(H+'A1,"펜, 검정","1,200",3\n')["A1"]=={"name":"펜, 검정","price":1200,"qty":3})
    ok(lambda:list(st(H+"A1,연필,-5,3\nA2,공책,2500,-1\nA3,자,abc,1\nA4,풀,100,1\n"))==["A4"])   # 바깥 입력 검사
    ok(lambda:list(st(H+",이름,100,1\nA4,풀,100,1\n"))==["A4"])                                    # 빈 코드
    ok(lambda:list(st(H+"A1,연필\nA4,풀,100,1\n"))==["A4"])                                        # 칸 모자람
    ok(lambda:"A4" in st("\ufeff"+H+"A4,풀,100,1\n"))                                              # 엑셀 BOM
    ok(lambda:up(Store(),H+"A1,연필,-5,3\nA4,풀,100,1\n") not in (None,[],{}))                     # 결과를 알려 줌
if k=='wish':
    from app.order import create
    from app.page import render
    D=date(2026,12,1)
    def bad(v):
        try: create({"name":"김","wish_date":v},D); return False
        except ValueError: return True
    ok(lambda:str(create({"name":"김","wish_date":"2026-12-02"},D)["wish_date"])=="2026-12-02")
    ok(lambda:str(create({"name":"김","wish_date":"2026-12-15"},D)["wish_date"])=="2026-12-15")
    ok(lambda:not create({"name":"김"},D).get("wish_date") and not create({"name":"김","wish_date":""},D).get("wish_date"))
    ok(lambda:bad("2026-12-01")); ok(lambda:bad("2026-12-16")); ok(lambda:bad("내일"))             # 바깥 입력 검사
    h=render(D); ok(lambda:'wish_date' in h and '2026-12-02' in h and '2026-12-15' in h)
print(k,sum(o),'/',len(o),o)
