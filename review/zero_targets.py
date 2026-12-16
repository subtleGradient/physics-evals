
import sys, os, warnings, json, glob, yaml
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.')
warnings.filterwarnings('ignore')
import numpy as np
from harness import evalspec
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    y=yaml.safe_load(open(f)); eid=y['id']
    try: ev=evalspec.load(eid)
    except Exception as e: print(eid,'LOAD ERR',str(e)[:60]); continue
    n=0; z=0; ids=[]
    for c in ev.cases:
        for name,t in c['targets'].items():
            t=np.atleast_1d(np.asarray(t,dtype=float)); n+=t.size; k=int((t==0).sum()); z+=k
            if k: ids.append(c['id'])
    if z:
        txt=open(f).read().lower()
        words=[w for w in ['upper limit','one-sided','limit','bound','centred on zero','null'] if w in txt]
        print(f"{eid:45s} counts={y.get('counts',True)!s:5s} zero targets {z}/{n}  cases {ids[:6]}  words {words}")
