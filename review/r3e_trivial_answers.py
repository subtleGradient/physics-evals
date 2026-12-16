
"""Score the trivial answers on every counted eval: zero, the centre of the declared prior, an input handed back.

For each eval with counts != false: the verdict and closeness (harness.scoring, all cases) of
  zero      0 for every number asked
  centre    the midpoint of a uniform prior, the geometric mean of a loguniform one
  echo      each numeric input of the case whose shape fits the output, handed back unchanged (best one reported;
            'same-unit' when the last token of the input's name equals the last token of the output's name)
next to the status quo's closeness and verdict from results/status-quo/ (whatever run wrote that file last).
Writes nothing outside /tmp.  Usage: python3 review/r3e_trivial_answers.py [--json out.json]
"""
import sys, os, warnings, json, glob, math
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') if os.path.basename(os.path.dirname(os.path.abspath(__file__)))=='review' else os.path.expanduser('~/physics-evals'))
sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np, yaml
from harness import evalspec, scoring

def shape_like(value, target):
    t=np.asarray(target,dtype=float)
    if t.ndim==0: return float(value) if np.ndim(value)==0 else None
    v=np.asarray(value,dtype=float)
    if v.ndim==0: return np.full(t.shape,float(v)).tolist()
    return v.tolist() if v.shape==t.shape else None

def score(ev, answers):
    try:
        s=scoring.score_eval(ev,answers)['all']
        return s.get('verdict'), s.get('closeness'), bool(s.get('marginal'))
    except Exception as e:
        return 'ERR '+str(e)[:40], None, False

def numeric(v):
    try:
        a=np.asarray(v,dtype=float); return np.isfinite(a).all()
    except Exception: return False

rows=[]
board=json.load(open('scoreboard/scoreboard.json')); preview=set(board.get('preview_packs',[]))
for f in sorted(glob.glob('evals/*/*/eval.yaml')):
    spec=yaml.safe_load(open(f)); eid=spec['id']
    if not spec.get('counts',True): continue
    try: ev=evalspec.load(eid)
    except Exception as e:
        rows.append(dict(id=eid,error=str(e)[:60])); continue
    outs=spec['outputs']
    def answers(fn):
        a={}
        for c in ev.cases:
            o={}
            for name,t in c['targets'].items():
                v=fn(c,name,t)
                if v is None: return None
                o[name]=v
            a[c['id']]={'outputs':o}
        return a
    def centre(c,name,t):
        p=outs[name]['prior']; x=math.sqrt(p['lo']*p['hi']) if p['kind']=='loguniform' else 0.5*(p['lo']+p['hi'])
        return shape_like(x,t)
    res={'zero':score(ev,answers(lambda c,n,t: shape_like(0.0,t))), 'centre':score(ev,answers(centre))}
    # echo: every input name present in all cases
    names=set(ev.cases[0]['inputs'])
    for c in ev.cases: names&=set(c['inputs'])
    best=None
    for inp in sorted(names):
        if not all(numeric(c['inputs'][inp]) for c in ev.cases): continue
        a=answers(lambda c,n,t,inp=inp: shape_like(c['inputs'][inp],t))
        if a is None: continue
        v,cl,mg=score(ev,a)
        same=any(inp.split('_')[-1]==o.split('_')[-1] for o in outs)
        if cl is not None and (best is None or cl>best[1]): best=(v,cl,mg,inp,same)
    res['echo']=best
    sq=None; r='results/status-quo/'+eid.replace('/','__')+'.json'
    if os.path.exists(r):
        d=json.load(open(r))
        if d.get('implemented') and d['score'].get('all',{}).get('answered'):
            a=d['score']['all']; sq=(a.get('verdict'),a.get('closeness'),bool(a.get('marginal')))
    rows.append(dict(id=eid,preview=eid.split('/')[0] in preview,cases=len(ev.cases),zero=res['zero'],centre=res['centre'],echo=res['echo'],status_quo=sq))
out=sys.argv[sys.argv.index('--json')+1] if '--json' in sys.argv else '/tmp/trivial_answers.json'
json.dump(rows,open(out,'w'),indent=0,default=str)
def fmt(x):
    if x is None: return '-'
    v,cl=x[0],x[1]
    return f"{v} {'' if cl is None else '%.0f%%'%(100*cl)}"
for r in rows:
    if 'error' in r: print(r['id'],'NOT LOADED',r['error']); continue
    e=r['echo']; print(f"{r['id']:46s} sq {fmt(r['status_quo']):14s} zero {fmt(r['zero']):14s} centre {fmt(r['centre']):14s} echo {fmt(e):14s} {('['+e[3]+(' same-unit' if e[4] else '')+']') if e else ''}")
