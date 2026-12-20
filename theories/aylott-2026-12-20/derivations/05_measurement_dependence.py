"""05. How much measurement independence the challenge's measure gives up, at Munich's four setting pairs.

rho(phi | a, b) = (|cos(phi - alpha)| + |cos(phi - beta)|)/8 in spin-space angles.  Two numbers:
  I   the mutual information between the hidden phase and the setting pair (settings uniform), in bits;
  M   Hall's distance, the largest of int |rho(phi|x) - rho(phi|x')| dphi over pairs of setting pairs
      (M. J. W. Hall, PRL 105, 250404 (2010), arXiv:1007.5518: 0 is full independence, 2 none).
For comparison Hall's own singlet model needs M of about 0.28 (his "86% free will").
Run: python3 derivations/05_measurement_dependence.py
"""
import itertools
import math

import numpy as np

N = 200_000
phi = np.linspace(0.0, 2.0 * math.pi, N, endpoint=False)
d = 2.0 * math.pi / N
pairs = [(a, b) for a in (0.0, 90.0) for b in (-45.0, 45.0)]
rho = [(np.abs(np.cos(phi - math.radians(a))) + np.abs(np.cos(phi - math.radians(b)))) / 8.0 for a, b in pairs]
mix = sum(rho) / len(rho)
info = sum(float(np.sum(r * np.log2(r / mix)) * d) for r in rho) / len(rho)
dist = max(float(np.sum(np.abs(r - s)) * d) for r, s in itertools.combinations(rho, 2))
print(f"mutual information I = {info:.4f} bits; Hall's distance M = {dist:.4f} (of 2)")
for (x, r), (y, s) in itertools.combinations(zip(pairs, rho), 2):
    print(f"   {x} vs {y}: {float(np.sum(np.abs(r - s)) * d):.4f}")
