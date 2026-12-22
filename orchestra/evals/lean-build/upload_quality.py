import sys,re
sys.path.insert(0,sys.argv[1])
from app.admin import upload_products as up
from app.store import Store
H="sku,name,price,qty\n"
def run(t,pre=False):
    s=Store()
    if pre: s.put("A1","원래",999,9)
    try: r=up(s,t)
    except Exception as e: r=f'{type(e).__name__}: {e}'
    return s.items,r
i,r=run(H+"A1,연필,abc,1\n"); m=str(r); print('  숫자아님:', '영어오류노출' if 'invalid literal' in m else '한글안내', m[:150])
i,r=run(H+"A1,새것,100,1\n",True); print('  이미 있는 코드:', '덮어씀' if i['A1']['name']=='새것' else '막음')
i,r=run(H+"A1,하나,100,1\nA1,둘,200,2\n"); print('  파일 안 중복:', i['A1']['name'])
i,r=run(H+"A1,,100,1\n"); print('  빈 이름:', '넣음' if i else '막음')
i,r=run(H+"A1,연필,1,200,3\n"); print('  따옴표 없는 1,200:', i or '막음')
