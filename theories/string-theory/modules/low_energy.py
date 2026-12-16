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

The cosmology pack is answered on the same terms as the status quo answers it: flat Lambda-CDM with
the cosmological constant, the matter density, the Hubble constant and the spectral index as FITTED
INPUTS (copied from theories/status-quo with their status words).  String theory does not predict
any of the four without a choice of vacuum; neither does general relativity.  The cells are the
status quo's, borrowed, and nothing in them is a prediction of string theory.

Nothing is computed from a string action here.  The statement "the low-energy limit is general
relativity" is a textbook result (the massless spin-2 state of the closed string; the vanishing of
the sigma-model beta functions gives Einstein's equations at lowest order in alpha'), taken as a
postulate of this implementation, not re-derived.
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
