"""Flat Lambda-CDM: the Tolman surface-brightness exponent.  Additive module (helper pk-decisive, session 3).

The law.  In a Robertson-Walker metric a source of luminosity L and proper radius R at redshift z is received
with flux L / [4 pi D_M^2 (1 + z)^2] (each photon arrives with 1/(1 + z) of its energy, and photons arrive
1/(1 + z) as often) and subtends the angle R (1 + z) / D_M (the light left when the source was closer by
1 + z).  Flux per solid angle: proportional to (1 + z)^-4, with the distance D_M cancelled; whatever a(t) is.

What the eval asks is the exponent the published reduction would measure.  Two more terms:
  - evolution.  Stars fade; the row has no stellar-population calculation and takes the midpoint the eval
    offers, unchanged.  That number, not anything in this row, carries most of the answer's uncertainty.
  - frame.  The reduction assumed linear radii from a q0 = 1/2 distance; this row's radii differ by the ratio
    of its own angular-size distance to that one.

Angular-size distance: D_M / (1 + z) of the flat Lambda-CDM background of modules/cosmology.py (Omega_m fitted).
"""
import sys

import numpy as np
from pe_theory import observable

LAW_EXPONENT = 4.0


def angular_size_distance(z, ctx):
    """In units of c/H0."""
    background = sys.modules["theory_module_cosmology"].background(ctx)
    return background.transverse_distance(z) / (1.0 + z)


@observable("cosmo.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    # Luminosity evolution is not computed by this row: the midpoint offered by the eval is taken as it is.
    evolution = list(np.atleast_1d(np.asarray(inputs["passive_evolution_exponent"], dtype=float)))
    answers = []
    for index, suffix in enumerate(("r", "i")):
        z = np.asarray(inputs[f"redshift_{suffix}"], dtype=float)
        reference = np.asarray(inputs[f"reference_distance_c_over_h0_{suffix}"], dtype=float)
        frame = inputs["exponent_per_dex_of_radius"] * float(np.mean(np.log10(angular_size_distance(z, ctx) / reference)))
        answers.append(LAW_EXPONENT - evolution[index] + frame)
    return {"apparent_exponent": answers}
