"""Primordial helium in the strained-spacetime universe.  Additive module (helper pk-cross, session 3, at the
lead's request).

The row's own part is the expansion rate.  At the temperatures of nucleosynthesis the scale factor is far
below the unstrained one, and the elastic energy of the row, Omega_elastic [(x^2 (1+z)^2 - 1)/(x^2 - 1)]^2 with
x = 1/a0, grows exactly as (1+z)^4: it is one more radiation-like density, smooth, with a fixed ratio to the
density of one neutrino species.  That ratio is the same number the row gives the eval
cosmology/planck2018-radiation-density (its n_eff minus the neutrinos').  Neutrons, protons, the weak rates and
the deuteron are not the row's: matter is minimally coupled (arXiv:0903.4096, p.15) and is the status quo's.
So the answer is the status quo's integration (borrowed unchanged, theories/status-quo/modules/nucleosynthesis.py)
with the expansion driven by three neutrino families plus the elastic energy counted in families.

No number is fitted here.  a0, Omega_m and H0 are the row's fitted parameters (fitted to distances and the CMB
acoustic scale, not to any abundance); the helium cell is out of sample.
"""
import math

from pe_cosmology import blackbody_density_parameter, neutrino_to_photon_density
from pe_theory import borrow, observable

status_quo = borrow("status-quo", "modules/nucleosynthesis.py", only=[])
LARGE_REDSHIFT = 10.0 ** 9          # any redshift far above a0: the ratio below no longer depends on it


def elastic_density(z, a0):
    """Elastic energy density over its value today; the same expression as in modules/cosmology.py of this row
    (repeated, not imported: importing that module would register its observables a second time)."""
    x2 = 1 / a0 ** 2
    return ((x2 * (1 + z) ** 2 - 1) / (x2 - 1)) ** 2


def elastic_energy_in_neutrino_families(ctx):
    """The early elastic energy over the energy of one neutrino family (both scale as (1+z)^4 when 1+z >> a0)."""
    h0, a0, omega_m = (ctx.parameters[name] for name in ("H0_km_s_mpc", "a0_scale_factor_today", "Omega_m"))
    omega_gamma = blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants) / (h0 / 100) ** 2
    omega_elastic = 1 - omega_m - omega_gamma * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"]))
    one_family = neutrino_to_photon_density(1) * omega_gamma * (1 + LARGE_REDSHIFT) ** 4
    return omega_elastic * elastic_density(LARGE_REDSHIFT, a0) / one_family


@observable("cosmo.primordial_helium")
def primordial_helium(inputs, ctx):
    families = inputs["neutrino_families"] + elastic_energy_in_neutrino_families(ctx)
    arguments = (inputs["baryon_density_kg_m3"], inputs["cmb_temperature_k"], inputs["neutron_lifetime_s"],
                 inputs["deuteron_binding_energy_mev"], families, ctx.constants)
    central = status_quo.helium_fraction(*arguments, ctx.parameters["dd_fusion_fraction_of_unitarity"])
    low, high = (status_quo.helium_fraction(*arguments, fraction) for fraction in status_quo.FRACTION_RANGE)
    sigma = math.hypot(0.5 * abs(high - low), ctx.constants["alpha"] * central)
    return {"helium_nucleon_fraction": central}, {"sigma": {"helium_nucleon_fraction": sigma}}
