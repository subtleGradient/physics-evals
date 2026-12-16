"""Asymptotically safe gravity far below the Planck scale is general relativity.

The scenario (Weinberg 1979; Reuter 1998) is that the renormalization-group flow of gravity reaches
an interacting fixed point at high energy, so that the quantum field theory of the metric is
predictive without new fields.  Below the Planck scale Newton's constant stops running and the
effective action is the Einstein-Hilbert one, with higher-curvature terms suppressed by powers of
(curvature x Planck length^2): below 1e-70 for every eval of the gravity and dynamics packs.
The gravity, dynamics and Lorentz packs are therefore answered by general relativity's modules,
borrowed from theories/status-quo and flagged as borrowed.  Nothing of the fixed point is computed
here.
"""
from pe_theory import Abstain, borrow, observable

borrow("status-quo", "modules/lorentz.py")
borrow("status-quo", "modules/gravity.py")
# The cosmological constant is a relevant coupling at the fixed point: a free parameter.
borrow("status-quo", "modules/dynamics.py", exclude=["orbit.anomalous_acceleration"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    raise Abstain("needs the cosmological constant, which is a free (relevant) parameter of the fixed point")
