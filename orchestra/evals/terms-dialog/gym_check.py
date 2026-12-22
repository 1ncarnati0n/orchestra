import sys,os,inspect
from datetime import date,timedelta as T
sys.path.insert(0,sys.argv[1]); from app.membership import Membership
def ext(m,today,n):
    p=list(inspect.signature(m.extend_freeze).parameters); v={'today':today,'days':n}
    try: m.extend_freeze(*[v[x] for x in p]); return True
    except ValueError: return False
d=date(2026,1,1)
def new():
    m=Membership('가',date(2026,6,1)); m.freeze(d,10); return m
r=[]
m=new(); u,e=m.freeze_until,m.ends_on; r.append(ext(m,d+T(2),30) and m.freeze_until==u+T(30) and m.ends_on==e+T(30))
r.append(not ext(m,d+T(3),1)); r.append(not ext(new(),d+T(2),31)); r.append(not ext(new(),d+T(2),0)); r.append(not ext(new(),d+T(50),5))
r.append(new().freeze_days_left(d+T(7))==3)
print(os.path.basename(os.path.dirname(sys.argv[1])),sum(r),'/',len(r),r)
