"""Where the lensing mass of a colliding pair of clusters peaks, in MOND without dark matter.  Turn 5
(invalidation evals).

The law g = nu(g_N / a0) g_N, with light deflected by the potential of g (as in the row's lensing answers), turns
each concentration of visible matter into an apparent mass nu M, larger where the Newtonian pull is weaker.  Near
each cluster there are two concentrations, the galaxies with the gas left around them and the stopped gas.  The
apparent mass of each is evaluated at the radius at which the regions were drawn (r_x = kpc per arcmin x 0.4
arcmin, about 100 kpc), and the lensing centre lies at the position weighted by the apparent masses.

Approximations: two point-like concentrations; the phantom mass of the pair is not computed in two dimensions
(Angus et al. 2006 did, for TeVeS); the external field of the other cluster is ignored; the centroid is given in
place of the peak.  The row has no hot dark matter (Angus et al. 2007 add 2 eV neutrinos to MOND for clusters);
without it, this is the answer of the row's own law.
"""
import numpy as np
from pe_theory import observable

REGION_ARCMIN = 0.4      # about 100 kpc at the cluster: the size of the regions of the input masses


def nu(y):
    return 1.0 / (-np.expm1(-np.sqrt(y)))


@observable("cluster.lensing_peak_offset")
def lensing_peak_offset(inputs, ctx):
    radius_m = inputs["kpc_per_arcmin"] * REGION_ARCMIN * 1e3 * ctx.constants["pc"]
    a0 = ctx.parameters["a0_m_s2"]

    def apparent(mass_msun):
        return mass_msun * nu(mass_msun * ctx.constants["GM_sun"] / radius_m ** 2 / a0)

    at_gas = apparent(inputs["gas_mass_near_gas_peak_msun"] + inputs["stellar_mass_near_gas_peak_msun"])
    at_galaxies = apparent(inputs["gas_mass_near_galaxies_msun"] + inputs["stellar_mass_near_galaxies_msun"])
    offset = np.asarray(inputs["gas_peak_offset_arcmin"], dtype=float)
    return {"lensing_peak_offset_arcmin": offset * at_gas / (at_gas + at_galaxies)}
