"""결과 표. 사용: report.py <결과 폴더>"""
import sys,os,glob,json,re,subprocess
H=os.path.dirname(os.path.abspath(__file__))
for d in sorted(glob.glob(sys.argv[1]+'/*')):
    n=os.path.basename(d); k=n.split('-')[0]; code=test=0; new=[]; f=''; block=False
    for l in open(d+'/diff'):
        if l.startswith('diff --git'): f=l.split(' b/')[-1].strip(); block=False
        elif l.startswith('new file'): new.append(f)
        elif l.startswith('+') and not l.startswith('+++'):
            t=l[1:].strip()
            if not t or t.startswith(('#','<!--')): continue
            if t.startswith('"""') and t.count('"""')==1 or t.endswith('"""') and block: block=not block; continue
            if block or t.startswith('"""'): continue
            if 'test' in f: test+=1
            elif not f.endswith('.md'): code+=1
    r=[json.loads(l) for l in open(d+'/out.jsonl') if '"type":"result"' in l]
    c='' if k=='n2' else subprocess.run([sys.executable,'-B',H+'/check.py',k,d+'/repo'],capture_output=True,text=True).stdout.strip()
    print(n,'코드',code,'시험',test,'새 파일',new,'$',round(r[-1]['total_cost_usd'],3) if r else '없음',r[-1]['duration_ms']//1000 if r else '',c)
