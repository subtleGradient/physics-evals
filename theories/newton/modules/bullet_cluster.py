"""Where the lensing mass of a colliding pair of clusters peaks, with Newtonian gravity of the visible matter only.
Turn 5 (invalidation evals).

Light is bent by the visible matter (gas and stars) and nothing else.  Near each cluster there are two
concentrations: the galaxies with the gas left around them, and the gas that was stopped.  The lensing mass
follows the visible mass; its centre lies on the line between the two concentrations at the mass-weighted
position.  Approximation: the centroid is given in place of the peak.  For two concentrations of comparable mass
the peak of the sum lies at or near the heavier one, which here is the gas, so the centroid is the answer most
favourable to this row.
"""
import numpy as np
from pe_theory import observable


@observable("cluster.lensing_peak_offset")
def lensing_peak_offset(inputs, ctx):
    at_gas = inputs["gas_mass_near_gas_peak_msun"] + inputs["stellar_mass_near_gas_peak_msun"]
    at_galaxies = inputs["gas_mass_near_galaxies_msun"] + inputs["stellar_mass_near_galaxies_msun"]
    offset = np.asarray(inputs["gas_peak_offset_arcmin"], dtype=float)
    return {"lensing_peak_offset_arcmin": offset * at_gas / (at_gas + at_galaxies)}
