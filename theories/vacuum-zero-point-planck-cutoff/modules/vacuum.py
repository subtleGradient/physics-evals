"""The vacuum energy density as the fourth power of the reduced Planck mass.

    rho_Lambda ~ m_p^4 = (8 pi G)^-2          (hbar = c = 1; Ahmed et al. 2002, p.1)

Restoring units, the mass density is c^5 / (hbar G^2) / (8 pi)^2: the Planck density over (8 pi)^2.
The eval asks for the density in units of the Planck density, so no measured constant enters.
"""
import math

from pe_theory import observable


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    return {"vacuum_density_planck_units": 1 / (8 * math.pi) ** 2}
