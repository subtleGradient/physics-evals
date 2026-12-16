"""Adapter: the eval's questions put to astropy.cosmology.Planck18, the realization the library ships.

No physics is written here.  Every number comes from a method of the library's FlatLambdaCDM object; the
adapter converts units and, where the eval defines a combination the library has no method for, forms it
from the library's outputs exactly as the eval's text defines it (two places, marked).
"""
import numpy as np
from astropy import constants as astropy_constants
from astropy.cosmology import Planck18 as MODEL
from pe_theory import Abstain, observable


def _array(value):
    return np.atleast_1d(np.asarray(value, dtype=float))


def _distance_modulus(inputs):
    z_cmb = _array(inputs["z_cmb"])
    z_hel = _array(inputs.get("z_hel", z_cmb))
    # The library's modulus at the cosmological redshift; the eval says the observed (heliocentric) redshift
    # enters only the (1 + z) factor of the luminosity distance, so that factor is exchanged.
    return MODEL.distmod(z_cmb).to_value("mag") + 5.0 * np.log10((1.0 + z_hel) / (1.0 + z_cmb))


@observable("cosmo.distance_modulus")
def distance_modulus(inputs, ctx):
    return {"mu_mag": _distance_modulus(inputs)}


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    return {"mu_mag": _distance_modulus(inputs)}


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    return {"H_km_s_Mpc": MODEL.H(_array(inputs["z"])).to_value("km/(s Mpc)")}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    return {"T_K": MODEL.Tcmb(_array(inputs["z"])).to_value("K")}


@observable("cosmo.bao")
def bao(inputs, ctx):
    z = _array(inputs["z_eff"])
    names = inputs["quantity"]
    names = [names] * z.size if isinstance(names, str) else list(names)
    transverse = MODEL.comoving_transverse_distance(z).to_value("Mpc")
    radial = (astropy_constants.c / MODEL.H(z)).to_value("Mpc")
    # The library has no volume-averaged distance; this is the eval's definition of it, from the two above.
    volume = np.cbrt(z * transverse ** 2 * radial)
    table = {"DM_over_rd": transverse, "DH_over_rd": radial, "DV_over_rd": volume}
    try:
        return {"distance_over_rd": [float(table[name][index]) for index, name in enumerate(names)]}
    except KeyError as error:
        raise Abstain(f"unknown distance {error}") from None


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    raise Abstain("astropy.cosmology integrates the homogeneous background only: it has no sound horizon, so the ruler cannot be computed")


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    raise Abstain("astropy.cosmology integrates the homogeneous background only: it has no sound horizon")


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("the library holds the dark-energy density as a fitted parameter of its realization (Ode0); it does not compute it")


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("the spectral index is stored with the realization as metadata (a fitted number); the library computes no spectrum")


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    raise Abstain("the library has no method for the observed duration of an event at redshift z")
