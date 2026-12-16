
import sys, os, warnings, math
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np
from harness import evalspec, scoring
ev=evalspec.load('nuclear/magnetic-moments-odd-a')
def schmidt(Z,N,J,par,gsp=5.5857,gsn=-3.8261,quench=1.0):
    proton = Z%2==1
    gl=1.0 if proton else 0.0; gs=(gsp if proton else gsn)*quench
    # l from J and parity: l = J-1/2 or J+1/2 with parity (-1)^l
    l1=int(round(J-0.5)); l=l1 if (1 if l1%2==0 else -1)==par else l1+1
    if abs(J-(l+0.5))<1e-9: return gl*(J-0.5)+0.5*gs
    return J/(J+1)*(gl*(J+1.5)-0.5*gs)
T=np.array([float(np.atleast_1d(c['targets']['magnetic_moment_nm'])[0]) for c in ev.cases])
def score(f,label):
    pred=np.array([f(c['inputs']) for c in ev.cases]); a={c['id']:{'outputs':{'magnetic_moment_nm':float(p)}} for c,p in zip(ev.cases,pred)}
    s=scoring.score_eval(ev,a)['all']
    print(f"  {label:66s} closeness {s['closeness']:.3f} bits {s['matched_bits']:.0f}/{s['available_bits']:.0f} rms miss {np.sqrt(np.mean((pred-T)**2)):.2f} median |miss| {np.median(np.abs(pred-T)):.2f}")
print(len(T),'cases; rms of the targets',round(float(np.sqrt(np.mean(T**2))),2))
score(lambda i: schmidt(i['Z'],i['N'],i['J'],i['parity']),'Schmidt, free-nucleon g factors')
score(lambda i: schmidt(i['Z'],i['N'],i['J'],i['parity'],quench=0.7),'Schmidt with spin g factors times 0.7 (one chosen number)')
score(lambda i: schmidt(i['Z'],i['N'],i['J'],i['parity'],gsp=2.0,gsn=0.0),'Dirac nucleons: g_s = 2 for the proton, 0 for the neutron')
score(lambda i: 0.0,'zero for every nucleus')
score(lambda i: (1.0 if i['Z']%2 else -0.5),'+1 for an odd proton, -0.5 for an odd neutron (two numbers)')
