
import sys, os, warnings, math
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np
from harness import evalspec, scoring
ev=evalspec.load('nuclear/alpha-decay-half-lives')
Z=np.array([c['inputs']['Z'] for c in ev.cases],float); N=np.array([c['inputs']['N'] for c in ev.cases],float); Q=np.array([c['inputs']['Q_alpha_MeV'] for c in ev.cases],float)
T=np.array([float(np.atleast_1d(c['targets']['log10_alpha_half_life_s'])[0]) for c in ev.cases])
split=np.array([c.get('split','dev') for c in ev.cases]); dev=split=='dev'
print('cases',len(T),'dev',dev.sum(),'holdout',(~dev).sum())
def score(pred,label):
    a={c['id']:{'outputs':{'log10_alpha_half_life_s':float(p)}} for c,p in zip(ev.cases,pred)}
    s=scoring.score_eval(ev,a)
    for k in ('all','holdout'):
        x=s.get(k) or {}
        print(f"  {label:58s} {k:8s} verdict {x.get('verdict')} closeness {x.get('closeness',float('nan')):.3f} bits {x.get('matched_bits',0):.0f}/{x.get('available_bits',0):.0f} rms miss {np.sqrt(np.mean((pred-T)[dev if k=='dev' else (~dev if k=='holdout' else slice(None))]**2)):.2f} dex")
# Viola-Seaborg: (aZ+b)/sqrt(Q)+cZ+d fitted on dev
X=np.c_[Z/np.sqrt(Q),1/np.sqrt(Q),Z,np.ones_like(Z)]
coef,*_=np.linalg.lstsq(X[dev],T[dev],rcond=None); score(X@coef,'four fitted coefficients (Viola-Seaborg form), fitted on dev')
# one straight line in Zd/sqrt(Q)
X1=np.c_[(Z-2)/np.sqrt(Q),np.ones_like(Z)]; c1,*_=np.linalg.lstsq(X1[dev],T[dev],rcond=None); score(X1@c1,'one straight line in Z_d/sqrt(Q), two fitted numbers')
# Gamow with r0=1.2 fm(A_d^1/3+4^1/3), assault frequency v/2R, no fit
def gamow(Z,N,Q,r0=1.2):
    Zd=Z-2; Ad=Z+N-4; R=r0*(Ad**(1/3)+4**(1/3)); mu=4*Ad/(4+Ad)*931.494; e2=1.43996
    b=2*Zd*e2/Q; x=R/b
    G=2*np.sqrt(2*mu*Q)/197.327*b*(np.arccos(np.sqrt(x))-np.sqrt(x*(1-x)))
    v=np.sqrt(2*Q/mu)*2.998e23; f=v/(2*R)
    return np.log10(np.log(2)/f)+G/np.log(10)
score(gamow(Z,N,Q),'Gamow WKB, R = 1.2 fm (A_d^1/3 + 4^1/3), nothing fitted')
score(np.full_like(T,10.0),'a constant (the middle of the prior)')
