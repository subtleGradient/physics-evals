"""Gravity of one body.  By P1-P3 the medium obeys Einstein's equations, so the calculations are general
relativity's and are borrowed from status-quo's modules: orbits, light, clocks, gyroscopes, shadows; a massless
tensor wave (P2: the relabelling symmetry is exact); and an attraction between two stars that a uniform external
field does not change (the model has no response law since 0.5, and the dark component inside a binary is
negligible).

One statement here is the model's own.  The next gradient order (P7) adds a scalar mode of mass M, and with it a
Yukawa term to Newton's law,

    V(r) = -(G m1 m2 / r) [1 + (1/3) exp(-r M c / hbar)],

whose range is fixed by the same length that fixes the primordial fluctuations (modules/inflation.py): about
6e-30 m, some 4e5 Planck lengths.  The strength 1/3 is the known result for an R^2 term (Stelle 1978; from memory, not checked against a
file on this machine).  So the model has no departure of strength above 1/3 at any range, and none of any
strength at a range a laboratory can reach.
"""
from pe_theory import borrow, observable

import inflation

borrow("status-quo", "modules/gravity.py")
borrow("status-quo", "modules/modified_gravity_tests.py", only=["gravity.graviton_mass", "binary.gravity_boost", "orbit.external_field_quadrupole"])
# Kepler's third law and the Moon test were borrowed here for fifteen minutes (LEDGER.md, late entries, second
# batch) and taken out again for evenness: no other row that contains general relativity is given them, they test
# Newton, whom every metric theory contains, and nothing of this model (modules/out_of_scope.py has the reason).

PLANCK_PIVOT_PER_MPC = 0.05       # the scale at which the amplitude in the manifest is quoted (Planck's pivot)


@observable("gravity.inverse_square_deviation_range")
def inverse_square_deviation_range(inputs, ctx):
    if inputs["strength_alpha"] > 1 / 3:
        return {"range_m": 0.0}
    return {"range_m": inflation.breathing_mode_range_m(ctx, PLANCK_PIVOT_PER_MPC)}
