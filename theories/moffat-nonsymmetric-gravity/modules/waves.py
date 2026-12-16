"""Waves in Moffat's massive nonsymmetric gravity, linear approximation (gr-qc/9411006, Sec. 3): borrowed.

"The antisymmetric and symmetric field equations ... decouple to lowest order; the symmetric
equations are the usual Einstein field equations in the linear approximation.  The skew equations
are (box + mu^2) psi = J" (Eqs. 3.6-3.7).  So the long-range radiation is that of linearized general
relativity, two tensor polarizations on the light cone, and the two answers are general relativity's,
borrowed from theories/status-quo.  The antisymmetric field is a massive spin-1+ field (Eqs. 3.13-3.14)
of range 1/mu; the paper gives no value of mu, so nothing is said about an admixture of it in a detector.
"""
from pe_theory import borrow

borrow("status-quo", "modules/dynamics.py", only=["gw.speed"])
borrow("status-quo", "modules/lorentz.py", only=["gw.polarization_content"])
