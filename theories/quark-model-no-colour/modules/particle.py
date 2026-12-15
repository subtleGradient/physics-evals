"""Fractionally charged quarks without colour."""
import numpy as np
from pe_theory import observable

CHARGES = [2 / 3, -1 / 3, -1 / 3, 2 / 3, -1 / 3]          # u d s c b


@observable("collider.r_ratio")
def r_ratio(inputs, ctx):
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    open_flavours = 3 + (energies > ctx.parameters["open_charm_threshold_gev"]) + (energies > ctx.parameters["open_bottom_threshold_gev"])
    return {"r_hadrons": [sum(charge ** 2 for charge in CHARGES[:count]) for count in open_flavours]}
