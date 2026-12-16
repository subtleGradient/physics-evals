
import sys, os, warnings
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.')
warnings.filterwarnings('ignore')
import numpy as np
from harness import evalspec, scoring
ids=sys.argv[2:]; N=int(sys.argv[1])
rng=np.random.default_rng(7)
for eid in ids:
    try:
        ev=evalspec.load(eid)
    except Exception as e:
        print(eid,'LOAD ERROR',str(e)[:100]); continue
    npass=0; nt=0
    ncase=len(ev.cases); nnum=0
    for it in range(N):
        answers={}
        for case in ev.cases:
            out={}
            for name,target in case['targets'].items():
                t=np.atleast_1d(np.asarray(target,dtype=float))
                pr=ev.spec['outputs'][name]['prior']
                if pr['kind']=='loguniform':
                    x=10**rng.uniform(np.log10(pr['lo']),np.log10(pr['hi']),t.size)
                else:
                    x=rng.uniform(pr['lo'],pr['hi'],t.size)
                out[name]=x.tolist() if np.ndim(target)>0 else float(x[0])
                if it==0: nnum+=t.size
            answers[case['id']]={'outputs':out}
        try:
            s=scoring.score_eval(ev,answers)
            v=s['all']['verdict']
        except Exception as e:
            v='ERR '+str(e)[:80]
        nt+=1; npass+= (v!="FAIL")
    print(f"{eid:55s} cases {ncase:3d} numbers {nnum:4d}  blind-draw not-FAIL {npass}/{nt}  last verdict {v}")
