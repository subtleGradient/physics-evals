
import sys, os, warnings, math
os.chdir(os.path.expanduser('~/physics-evals')); sys.path.insert(0,'.'); warnings.filterwarnings('ignore')
import numpy as np
from harness import evalspec, scoring
ev=evalspec.load('atomic/sodium-series-terms')
RY=13.605693122994*(1/(1+5.48579909065e-4/22.98976928))   # Rydberg for sodium-23 reduced mass, eV
def nstar(E): return math.sqrt(RY/E)
rows=[]; ans_r={}; ans_z={}; ans_h={}
for c in ev.cases:
    i=c['inputs']; n=i['n']; t=float(np.atleast_1d(c['targets']['binding_energy_ev'])[0]); s=float(np.sqrt(np.diag(scoring.case_covariance(c,'binding_energy_ev',np.atleast_1d(np.asarray(c['targets']['binding_energy_ev'],dtype=float)))))[0])
    n1,E1,n2,E2=i['known_n_near'],i['known_binding_ev_near'],i['known_n_far'],i['known_binding_ev_far']
    d1=n1-nstar(E1); d2=n2-nstar(E2)
    # Rydberg: constant defect from the nearest member
    Er=RY/(n-d1)**2
    # Ritz: defect linear in binding energy, solved by iteration
    b=(d1-d2)/(E1-E2); a=d1-b*E1
    E=Er
    for _ in range(60): E=RY/(n-(a+b*E))**2
    Eh=RY/n**2
    rows.append((c['id'],t,s,(Er-t)/t,(E-t)/t,(Eh-t)/t,(E-t)/s))
    ans_r[c['id']]={'outputs':{'binding_energy_ev':Er}}; ans_z[c['id']]={'outputs':{'binding_energy_ev':E}}; ans_h[c['id']]={'outputs':{'binding_energy_ev':Eh}}
for r in rows: print(f"{r[0]:18s} target {r[1]:.8f} sigma {r[2]:.1e}  Rydberg rel {r[3]:+.1e}  Ritz rel {r[4]:+.1e} ({r[6]:+.0f} sigma)  hydrogenic rel {r[5]:+.1e}")
for name,a in (('constant defect from one neighbour (Rydberg 1890)',ans_r),('defect linear in energy through two neighbours (Ritz 1903)',ans_z),('bare charge +1, no defect',ans_h)):
    s=scoring.score_eval(ev,a)['all']
    print(name,'| verdict',s['verdict'],'chi2/dof %.3g'%s['chi2_per_dof'],'closeness %.4f'%s['closeness'],'matched bits %.0f of %.0f'%(s['matched_bits'],s['available_bits']))
