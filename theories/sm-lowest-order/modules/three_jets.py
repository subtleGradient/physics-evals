"""Three-jet fraction against energy at lowest order, with this row's one-loop coupling.  Additive module (fixer-2,
session 3, at the request of the reviewer audit-rows-b: particle/three-jet-rate-energy names this row under
selected_for and the row had no answer).

At lowest order a three-jet event is a quark pair and one gluon, and at a fixed jet resolution the rate is alpha_s at
the collision energy times a function of the resolution alone.  The function cancels in a ratio:

    R3(E) = R3(E_ref) alpha_s(E) / alpha_s(E_ref),

with alpha_s the one-loop running coupling of modules/particle.py (alpha_s(M_Z) fitted on particle/alpha-s-running,
dev split; not refitted).  This is the status quo's formula (theories/status-quo/modules/qcd_jets.py) with the running
taken at one loop instead of two: the same physics one order lower, declared as such.  True to the row, no
uncertainty is stated: the next order and hadronisation are what the row leaves out.
"""
import sys

import numpy as np
from pe_theory import observable


@observable("collider.three_jet_fraction")
def three_jet_fraction(inputs, ctx):
    coupling = sys.modules["theory_module_particle"].alpha_s_one_loop
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    reference = coupling(float(inputs["reference_sqrt_s_gev"]), ctx)
    base = float(inputs["reference_three_jet_percent"])
    return {"three_jet_percent": [base * coupling(float(energy), ctx) / reference for energy in energies]}
