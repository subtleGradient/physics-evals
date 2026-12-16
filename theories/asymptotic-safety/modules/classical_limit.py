"""Asymptotically safe gravity far below the Planck scale is general relativity.

The scenario (Weinberg 1979; Reuter 1998) is that the renormalization-group flow of gravity reaches
an interacting fixed point at high energy, so that the quantum field theory of the metric is
predictive without new fields.  Below the Planck scale Newton's constant stops running and the
effective action is the Einstein-Hilbert one, with higher-curvature terms suppressed by powers of
(curvature x Planck length^2): below 1e-70 for every eval of the gravity and dynamics packs.
The gravity, dynamics and Lorentz packs are therefore answered by general relativity's modules,
borrowed from theories/status-quo and flagged as borrowed.  Nothing of the fixed point is computed
here.

The cosmology pack is answered on the same terms as the status quo answers it: flat Lambda-CDM with
the cosmological constant (a relevant coupling of the fixed point, hence a free parameter), the
matter density, the Hubble constant and the spectral index as FITTED INPUTS (copied from
theories/status-quo with their status words).  Nothing in those cells is a prediction of
asymptotic safety.
"""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py")
borrow("status-quo", "modules/gravity.py")
borrow("status-quo", "modules/dynamics.py")
borrow("status-quo", "modules/cosmology.py")
# Separate modules of the same borrowed Lambda-CDM (added to the status quo in session 3): its refusal to predict
# the size of Lambda, its postulated N_eff, and the stretch of intervals with redshift.
borrow("status-quo", "modules/dark_energy.py")
borrow("status-quo", "modules/relativistic_species.py")
borrow("status-quo", "modules/time_dilation.py")
