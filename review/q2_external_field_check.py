#!/usr/bin/env python3
"""Reviewer's check (audit-evals-a, 2026-12-15 20:26 PST): Milgrom's quadrupole integral (as printed in Hees et al.,
arXiv:1510.01369, Eqs. 10-12) evaluated independently of theories/mond/modules/solar_quadrupole.py, with McGaugh's
interpolating function, at four values of a0: the paper's (check against its Table 2, row nu-hat_1: -q = 0.131 and
0.175, Q2 = 31e-27 and 41e-27), the mond row's, fluid4d's (from its two fitted cosmological numbers) and the fork's.
Output in q2_external_field_check.out.  Nothing in the repository reads this file."""

import math, numpy as np
COSINE, CW = np.polynomial.legendre.leggauss(200)
NODE, NW = np.polynomial.legendre.leggauss(60)
PANELS = np.concatenate([np.linspace(0.0, 2.0, 21), np.linspace(2.0, 60.0, 59)[1:]])
nu = lambda y: 1.0/(-np.expm1(-np.sqrt(np.maximum(y,1e-30))))
def newt(eta):
    lo,hi=0.0,max(eta,1.0)
    for _ in range(200):
        m=0.5*(lo+hi)
        if m*nu(m)<eta: lo=m
        else: hi=m
    return 0.5*(lo+hi)
def q(eta):
    en=newt(eta); tot=0.0
    for l,r in zip(PANELS[:-1],PANELS[1:]):
        v=0.5*(r-l)*NODE+0.5*(r+l); w=0.5*(r-l)*NW
        v2=v[:,None]**2; xi=COSINE[None,:]
        arg=np.sqrt(en**2+v2**2+2*en*v2*xi)
        tot+=float(np.sum(w[:,None]*CW[None,:]*(nu(arg)-1)*(en*(3*xi-5*xi**3)+v2*(1-3*xi**2))))
    return 1.5*tot
GM=1.32712440018e20
for name,a0 in (('paper nu-hat_1',1.48e-10),('mond row',1.1e-10),('fluid4d',8.94e-11),('fork a0=c^2/(2 pi R_h0), R_h0 4200 Mpc?',299792458.0**2/(2*math.pi*4200e6*3.0857e16))):
    for ge in (1.9e-10,2.4e-10):
        Q=-1.5*q(ge/a0)*a0**1.5/math.sqrt(GM)
        print(f"{name:45s} a0={a0:.3e} g_e={ge:.1e} eta={ge/a0:.2f} -q={-q(ge/a0):.4f} Q2={Q:.3e}  sigma from (3+-3)e-27: {(Q-3e-27)/3e-27:.1f}")
