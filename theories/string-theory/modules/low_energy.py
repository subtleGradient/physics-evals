"""String theory on the evals of this repository: its low-energy limit.

At energies far below the string scale, and in a vacuum whose moduli (the dilaton included) are
massive, the effective field theory of any string vacuum with four large dimensions is general
relativity coupled to gauge fields and matter, with corrections suppressed by powers of
(energy / string scale) and of (curvature * string length^2).  For the solar system, binary
pulsars and the gravitational waves of LIGO those corrections are below 1e-60 if the string scale
is anywhere near the Planck scale, and nothing in this repository could see them.  So the gravity,
dynamics and Lorentz packs are answered by general relativity's own modules, borrowed from
theories/status-quo and flagged as borrowed: the cells show agreement with the status quo and can
favour neither.

Nothing is computed from a string action here.  The statement "the low-energy limit is general
relativity" is a textbook result (the massless spin-2 state of the closed string; the vanishing of
the sigma-model beta functions gives Einstein's equations at lowest order in alpha'), taken as a
postulate of this implementation, not re-derived.
"""
from pe_theory import Abstain, borrow, observable

borrow("status-quo", "modules/lorentz.py")
borrow("status-quo", "modules/gravity.py")
# The push of the cosmological constant on planetary orbits needs the value of the cosmological
# constant, which string theory does not predict without a choice of vacuum: answered below.
borrow("status-quo", "modules/dynamics.py", exclude=["orbit.anomalous_acceleration"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    raise Abstain("needs the cosmological constant, which is not predicted without choosing a vacuum")
