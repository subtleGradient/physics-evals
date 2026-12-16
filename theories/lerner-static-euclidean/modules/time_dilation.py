"""Static Euclidean universe of Lerner, Falomo and Scarpa: no time dilation.  Additive module (helper pk-decisive).

From [H1] and [H3] of modules/cosmology.py (arXiv:1405.0275).  The paper's flux law carries one factor of
(1 + z), "energy losses due to the redshift" (p.3), and its introduction (p.2) names the factor that is absent:
in an expanding universe "one factor of (1+z) is due to time-dilation (decrease in photons per unit time)",
while "in a static (non expanding) Universe ... the SB is expected to dim only by a factor (1 + z)".  Photons
arrive at the rate at which they were emitted, so a process that lasts dt at the source is seen to last dt:

    aging rate 1,   stretch exponent 0.

The paper does not discuss supernova light curves; that the duration of a light curve follows the photon
arrival rate is our inference (declared stated: false).
"""
import numpy as np
from pe_theory import observable


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    outputs = {}
    if "aging_rate" in ctx.outputs:
        outputs["aging_rate"] = np.ones_like(np.asarray(inputs["z"], dtype=float))
    if "stretch_exponent" in ctx.outputs:
        outputs["stretch_exponent"] = 0.0
    return outputs
