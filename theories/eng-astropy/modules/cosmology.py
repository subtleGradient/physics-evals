"""astropy.cosmology answering the background-cosmology questions with the realization it ships as Planck18.

Nothing is fitted or computed here.  Planck18 is the object an astronomer gets from
"from astropy.cosmology import Planck18": flat Lambda-CDM with the parameters of Planck 2018 (Paper VI,
Table 2, TT,TE,EE+lowE+lensing+BAO), one neutrino of 0.06 eV, typed into the library by its authors.
astropy.cosmology has no sound horizon and no recombination, so the two questions that need them are declined.
"""
import numpy as np
from pe_theory import observable, Abstain

try:
    import astropy.units as u
    from astropy.cosmology import Planck18 as MODEL
except Exception as error:  # the virtualenv is absent
    MODEL = None
    _WHY = f"library not installed: astropy ({type(error).__name__}); see docs/ENGINEERING.md"


def _need():
    if MODEL is None:
        raise Abstain(_WHY)


def _modulus(inputs):
    """5 log10(d_L / 10 pc), with d_L = (1 + z_hel) D_M(z_cmb) as the supernova compilations define it."""
    z_cmb = np.asarray(inputs["z_cmb"], dtype=float)
    z_hel = np.asarray(inputs.get("z_hel", z_cmb), dtype=float)
    distance = (1.0 + z_hel) * MODEL.comoving_transverse_distance(z_cmb).to_value(u.pc)
    return 5.0 * np.log10(distance / 10.0)


@observable("cosmo.distance_modulus")
def distance_modulus(inputs, ctx):
    _need()
    return {"mu_mag": _modulus(inputs)}


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    _need()
    return {"mu_mag": _modulus(inputs)}


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    _need()
    return {"H_km_s_Mpc": MODEL.H(np.asarray(inputs["z"], dtype=float)).to_value(u.km / u.s / u.Mpc)}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    _need()
    return {"T_K": MODEL.Tcmb(np.asarray(inputs["z"], dtype=float)).to_value(u.K)}


@observable("cosmo.bao")
def bao(inputs, ctx):
    """Distances in megaparsecs.  The evals of this observable profile one common factor (the ruler), which
    astropy.cosmology cannot compute; so the megaparsec stands in for it and only the shape is tested."""
    _need()
    z = np.asarray(inputs["z_eff"], dtype=float)
    names = inputs["quantity"]
    names = [names] * z.size if isinstance(names, str) else list(names)
    transverse = MODEL.comoving_transverse_distance(z).to_value(u.Mpc)
    radial = (MODEL.hubble_distance / MODEL.efunc(z)).to_value(u.Mpc)
    volume = np.cbrt(z * transverse ** 2 * radial)
    table = {"DM_over_rd": transverse, "DH_over_rd": radial, "DV_over_rd": volume}
    unknown = sorted(set(names) - set(table))
    if unknown:
        raise Abstain(f"out of scope: unknown distance {unknown}")
    return {"distance_over_rd": [float(table[name][index]) for index, name in enumerate(names)]}


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    raise Abstain("out of scope: astropy.cosmology has no sound horizon (no early-universe physics); see eng-camb")


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    raise Abstain("out of scope: astropy.cosmology has no sound horizon (no early-universe physics); see eng-camb")
