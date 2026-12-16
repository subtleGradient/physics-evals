
import glob,os,yaml,subprocess,json,sys,warnings
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
from harness import evalspec
import numpy as np
out=[]
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    log=subprocess.run(['git','log','--diff-filter=A','--format=%h %ad','--date=format:%m-%d %H:%M','--',f],capture_output=True,text=True).stdout.strip().split(chr(10))[-1]
    if log and log.split(' ',1)[1]<'12-16 01:30': continue
    y=yaml.safe_load(open(f)); eid=y['id']
    h=log.split()[0] if log else ''
    files=subprocess.run(['git','show','--stat','--format=','--name-only',h],capture_output=True,text=True).stdout.split() if h else []
    red_sep = not any(x.startswith('theories/') for x in files)
    try:
        ev=evalspec.load(eid); nc=len(ev.cases); nn=sum(np.atleast_1d(np.asarray(t,dtype=float)).size for c in ev.cases for t in c['targets'].values())
    except Exception as e: nc=nn=None
    r='results/status-quo/'+eid.replace('/','__')+'.json'; v='-'; x=None
    if os.path.exists(r):
        d=json.load(open(r))
        if d.get('implemented'): a=d['score'].get('all',{}); v=a.get('verdict'); x=a.get('chi2_per_dof')
        else: v='declines'
    rule=y.get('scoring',{}).get('pass') or {'p_min':0.0027}
    out.append(dict(id=eid,counts=bool(y.get('counts',True)),sel=y.get('selected_for') or [],cases=nc,numbers=nn,sq=v,chi=x,rule='band' if 'chi2_per_dof_max' in rule else 'p',red=red_sep,added=log.split(' ',1)[1][6:] if log else 'uncommitted',era=y.get('era')))
json.dump(out,open('/tmp/a3/all_new.json','w'),indent=0)
for o in out: print(f"{o['id']:48s} {'C' if o['counts'] else 's'} cases {o['cases']} n {o['numbers']} sq {o['sq']} {('%.3g'%o['chi']) if o['chi'] is not None and o['chi']==o['chi'] else ''} {o['rule']} red_separate={o['red']} {o['added']} sel={len(o['sel'])}")
print(len(out), sum(o['counts'] for o in out))
