
import sys, os, warnings, math
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np
from harness import evalspec, scoring
ev=evalspec.load('atomic/sodium-valence-levels')
RY=13.605693122994*(1/(1+5.48579909065e-4/22.98976928))
T=np.array([float(np.atleast_1d(c['targets']['binding_energy_ev'])[0]) for c in ev.cases])
def score(f,label):
    pred=np.array([f(c['inputs']) for c in ev.cases]); a={c['id']:{'outputs':{'binding_energy_ev':float(p)}} for c,p in zip(ev.cases,pred)}
    s=scoring.score_eval(ev,a)['all']
    print(f"  {label:72s} verdict {s['verdict']} closeness {s['closeness']:.3f} bits {s['matched_bits']:.0f}/{s['available_bits']:.0f} median |rel miss| {np.median(np.abs(pred/T-1)):.1e}")
score(lambda i: RY/i['n']**2,'bare charge +1: Rydberg/n^2 (hydrogen with sodium\'s labels)')
score(lambda i: RY/(i['n']-{0:1.35,1:0.86,2:0.01,3:0.0,4:0.0}[int(i['l'])])**2,'Rydberg with three remembered quantum defects (1.35, 0.86, 0.01)')
score(lambda i: RY/(i['n']-2)**2 if i['l']==0 else RY/i['n']**2,'n - 2 for s, n for the rest (one integer guess)')
score(lambda i: math.sqrt(1e-3*1e3),'centre of the prior (1 eV)')
score(lambda i: RY,'13.6 eV for every level')
