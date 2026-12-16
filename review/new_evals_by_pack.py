
import json,glob,os,yaml,subprocess,collections,sys
os.chdir(os.path.expanduser('~/physics-evals'))
th=sys.argv[1] if len(sys.argv)>1 else 'status-quo'
rows=collections.defaultdict(lambda: collections.defaultdict(list))
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    y=yaml.safe_load(open(f))
    t=subprocess.run(['git','log','--diff-filter=A','--format=%ad','--date=format:%m-%d %H:%M','--',f],capture_output=True,text=True).stdout.strip().split(chr(10))[-1]
    if t and t<'12-16 01:30': continue
    r='results/%s/'%th+y['id'].replace('/','__')+'.json'
    v='no result'
    if os.path.exists(r):
        d=json.load(open(r)); v=d['score'].get('all',{}).get('verdict') if d.get('implemented') else 'ABSTAIN'
    rows[y['id'].split('/')[0]]['counted' if y.get('counts',True) else 'shown'].append((y['id'].split('/')[1],v))
print('new evals only, row',th)
for p in sorted(rows):
    for k in ('counted','shown'):
        l=rows[p][k]; ans=[x for x in l if x[1] in ('PASS','TENSION','FAIL','PARTIAL')]
        print(f"{p:17s} {k:8s} {sum(x[1]=='PASS' for x in l)} PASS of {len(ans)} answered ({len(l)} evals)  non-pass: {[x for x in ans if x[1]!='PASS']}")
