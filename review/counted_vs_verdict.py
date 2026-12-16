
import json,glob,os,yaml,subprocess
os.chdir(os.path.expanduser('~/physics-evals'))
rows=[]
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    y=yaml.safe_load(open(f))
    t=subprocess.run(['git','log','--diff-filter=A','--format=%ad','--date=format:%m-%d %H:%M','--',f],capture_output=True,text=True).stdout.strip().split('\n')[-1]
    if t and t<'12-16 01:30': continue
    r='results/status-quo/'+y['id'].replace('/','__')+'.json'
    v=None
    if os.path.exists(r):
        d=json.load(open(r)); 
        if d.get('implemented'): v=d['score'].get('all',{}).get('verdict')
    rows.append((y['id'],y.get('counts',True),v,'status-quo' in (y.get('selected_for') or [])))
import collections
c=collections.Counter((a[1],a[2]) for a in rows)
for k in sorted(c,key=str): print(k,c[k])
print('counted, status-quo PASS, not selected_for status-quo:',[a[0] for a in rows if a[1] and a[2]=='PASS' and not a[3]])
print('counted non-PASS answered:',[ (a[0],a[2]) for a in rows if a[1] and a[2] not in ('PASS',None,'ABSTAIN')])
print('uncounted:',[ (a[0],a[2]) for a in rows if not a[1]])
