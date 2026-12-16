"""Loop quantum gravity on the evals of this repository: its assumed classical limit.

Loop quantum gravity is a canonical (and, as spin foams, covariant) quantization of general
relativity itself, with no new fields and no new dimensions.  Its intended classical limit is
general relativity.  That this limit is in fact recovered from the quantum theory is an open
problem of the programme (the semiclassical limit of the Hamiltonian constraint, the large-spin
limit of spin-foam amplitudes); it is TAKEN AS A POSTULATE here, and nothing is computed from spin
networks.  Quantum-geometry corrections to the classical answers are of the order of
(Planck length / curvature radius)^2, below 1e-70 for every eval of the gravity and dynamics packs.

So the gravity, dynamics and Lorentz packs are answered by general relativity's modules, borrowed
from theories/status-quo and flagged as borrowed.
"""
from pe_theory import Abstain, borrow, observable

# The photon time of flight is this variant's own statement (modules/dispersion.py).
borrow("status-quo", "modules/lorentz.py", exclude=["lorentz.photon_time_of_flight"])
borrow("status-quo", "modules/gravity.py")
# The push of the cosmological constant on planetary orbits needs the value of the cosmological
# constant, which is a free parameter of the theory (it enters the quantization as a given number).
borrow("status-quo", "modules/dynamics.py", exclude=["orbit.anomalous_acceleration"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    raise Abstain("needs the cosmological constant, which is a free parameter of the theory")
