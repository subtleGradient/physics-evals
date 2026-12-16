"""The classical tests: general relativity's answers, borrowed from theories/status-quo.

MOG's metric sector is general relativity's; the vector field adds the Yukawa term of the weak-field
acceleration, g_N alpha [1 - (1 + mu r) exp(-mu r)] ~ g_N alpha (mu r)^2 / 2 for mu r << 1.  With
1/mu = 24 kpc the correction in the solar system is 1e-19 of the Newtonian pull and below (numbers
per eval in README.md, computed by derivations/solar_system_correction.py), far under every datum
of the gravity pack, so the Schwarzschild geodesics of the status quo are returned unchanged and the
cells are flagged approximate and borrows:status-quo.  The black-hole shadow is the Schwarzschild
one: MOG's own black holes carry a vector charge and a separate alpha that its author fits to each
object, which is not implemented.
"""
from pe_theory import borrow

borrow("status-quo", "modules/gravity.py")
