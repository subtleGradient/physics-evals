"""Einstein-de Sitter: time dilation and Tolman's surface-brightness test, from this row's own metric.

Time dilation.  In the Robertson-Walker metric of this row an interval between two signals is stretched by
a(t_o)/a(t_e) = 1 + z: the aging rate is 1/(1 + z) and the stretch exponent is 1.

Tolman.  A source of proper radius R at redshift z subtends R (1 + z) / D_M and is received with flux
L / [4 pi D_M^2 (1 + z)^2], so the surface brightness falls as (1 + z)^-4 whatever a(t).  The eval asks for the
exponent its published reduction would measure, which adds two terms:
  - evolution: this row has no stellar-population calculation and takes the midpoint the eval offers, unchanged;
  - frame: the reduction assumed linear radii from a q0 = 1/2 distance; this row's angular-size distance
    (modules/cosmology.py) is that distance at low redshift, so the term is close to zero.

Until turn 5 both answers were borrowed from theories/milne; they are written here for this row's background.
"""
import sys

import numpy as np
from pe_theory import observable

LAW_EXPONENT = 4.0


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    outputs = {}
    if "aging_rate" in ctx.outputs:
        outputs["aging_rate"] = 1.0 / (1.0 + np.asarray(inputs["z"], dtype=float))
    if "stretch_exponent" in ctx.outputs:
        outputs["stretch_exponent"] = 1.0
    return outputs


def angular_size_distance(z, ctx):
    """In units of c/H0, from this row's own background."""
    background = sys.modules["theory_module_cosmology"].background(ctx)
    return background.transverse_distance(z) / (1.0 + z)


@observable("cosmo.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    evolution = list(np.atleast_1d(np.asarray(inputs["passive_evolution_exponent"], dtype=float)))
    answers = []
    for index, suffix in enumerate(("r", "i")):
        z = np.asarray(inputs[f"redshift_{suffix}"], dtype=float)
        reference = np.asarray(inputs[f"reference_distance_c_over_h0_{suffix}"], dtype=float)
        frame = inputs["exponent_per_dex_of_radius"] * float(np.mean(np.log10(angular_size_distance(z, ctx) / reference)))
        answers.append(LAW_EXPONENT - evolution[index] + frame)
    return {"apparent_exponent": answers}
