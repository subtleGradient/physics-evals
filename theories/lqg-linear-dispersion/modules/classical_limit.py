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

The cosmology pack is answered on the same terms as the status quo answers it: flat Lambda-CDM with
the cosmological constant, the matter density, the Hubble constant and the spectral index as FITTED
INPUTS (copied from theories/status-quo with their status words).  The theory predicts none of the
four; neither does general relativity.  Nothing in those cells is a prediction of loop quantum
gravity.
"""
from pe_theory import borrow

# The photon time of flight is this variant's own statement (modules/dispersion.py).
borrow("status-quo", "modules/lorentz.py", exclude=["lorentz.photon_time_of_flight"])
borrow("status-quo", "modules/gravity.py")
borrow("status-quo", "modules/dynamics.py")
borrow("status-quo", "modules/cosmology.py")
# Separate modules of the same borrowed Lambda-CDM (added to the status quo in session 3): its refusal to predict
# the size of Lambda, its postulated N_eff, and the stretch of intervals with redshift.
borrow("status-quo", "modules/dark_energy.py")
borrow("status-quo", "modules/relativistic_species.py")
borrow("status-quo", "modules/time_dilation.py")
