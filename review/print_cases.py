
import sys, os, warnings, json
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.')
warnings.filterwarnings('ignore')
import numpy as np
from harness import evalspec, scoring
for eid in sys.argv[1:]:
    ev=evalspec.load(eid)
    print('##',eid,len(ev.cases),'cases')
    for c in ev.cases[:int(os.environ.get('N','12'))]:
        def short(v):
            s=json.dumps(v,default=lambda o: np.asarray(o).tolist())
            return s if len(s)<260 else s[:260]+'...'
        sig={}
        for name,t in c['targets'].items():
            t=np.atleast_1d(np.asarray(t,dtype=float))
            sig[name]=np.round(np.sqrt(np.diag(scoring.case_covariance(c,name,t))),6).tolist()
        print('  ',c['id'],'| in',short(c['inputs']),'| target',short(c['targets']),'| sigma',short(sig), '| free_offset' if c.get('free_offset') else '')
