"""Adapter: the cosmology pack's questions put to CAMB (Code for Anisotropies in the Microwave Background).

CAMB solves the background and the linear perturbations of a Friedmann universe, with its own recombination
history.  The adapter sets the parameters declared in the manifest (the Planck 2018 base Lambda-CDM values;
everything else is CAMB's default, including one massive neutrino of 0.06 eV), calls the background solver
and reads distances, the expansion rate, the sound horizons and the acoustic angle from its results.
No physics is written here.  Two combinations are formed as the evals define them (marked).
"""
import camb
import numpy as np
from pe_theory import Abstain, observable

_CACHE = {}


def _background(ctx, omega_b_h2=None):
    hubble = float(ctx.parameters["H0_km_s_mpc"])
    baryons = float(ctx.parameters["omega_b_h2"] if omega_b_h2 is None else omega_b_h2)
    key = (hubble, baryons)
    if key not in _CACHE:
        matter = float(ctx.parameters["Omega_m"]) * (hubble / 100.0) ** 2          # Omega_m h^2, all matter
        # CAMB wants the cold dark matter separately: all matter less baryons and less the massive neutrino,
        # whose density CAMB itself reports for its default mass.
        neutrinos = camb.set_params(H0=hubble, ombh2=baryons, omch2=matter - baryons).omnuh2
        parameters = camb.set_params(H0=hubble, ombh2=baryons, omch2=matter - baryons - neutrinos)
        _CACHE[key] = camb.get_background(parameters)
    return _CACHE[key]


def _array(value):
    return np.atleast_1d(np.asarray(value, dtype=float))


def _distance_modulus(inputs, ctx):
    results = _background(ctx)
    z_cmb = _array(inputs["z_cmb"])
    z_hel = _array(inputs.get("z_hel", z_cmb))
    # Luminosity distance as the eval defines it: (1 + observed redshift) x transverse comoving distance.
    luminosity_mpc = (1.0 + z_hel) * results.comoving_radial_distance(z_cmb)
    return 5.0 * np.log10(luminosity_mpc) + 25.0


@observable("cosmo.distance_modulus")
def distance_modulus(inputs, ctx):
    return {"mu_mag": _distance_modulus(inputs, ctx)}


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    return {"mu_mag": _distance_modulus(inputs, ctx)}


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    return {"H_km_s_Mpc": _background(ctx).hubble_parameter(_array(inputs["z"]))}


def _bao(results, inputs, ruler):
    z = _array(inputs["z_eff"])
    names = inputs["quantity"]
    names = [names] * z.size if isinstance(names, str) else list(names)
    transverse = results.comoving_radial_distance(z)                         # flat: transverse = radial
    radial = 1.0 / results.h_of_z(z)                                         # c / H in Mpc
    volume = np.cbrt(z * transverse ** 2 * radial)                           # the eval's definition of D_V
    table = {"DM_over_rd": transverse, "DH_over_rd": radial, "DV_over_rd": volume}
    try:
        return {"distance_over_rd": [float(table[name][index]) / ruler for index, name in enumerate(names)]}
    except KeyError as error:
        raise Abstain(f"unknown distance {error}") from None


@observable("cosmo.bao")
def bao(inputs, ctx):
    results = _background(ctx)
    return _bao(results, inputs, results.get_derived_params()["rdrag"])


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    # The baryon density of the eval is used; the drag redshift is CAMB's own, from its recombination history.
    results = _background(ctx, inputs.get("omega_b_h2"))
    return _bao(results, inputs, results.get_derived_params()["rdrag"])


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    # The baryon density of the eval is used; the redshift of decoupling is CAMB's own.
    results = _background(ctx, inputs.get("omega_b_h2"))
    return {"theta_star_100": float(results.get_derived_params()["thetastar"])}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("the spectral index and the tensor ratio are inputs of CAMB (InitPower), not results")


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("the dark-energy density is what is left of the critical density after the fitted inputs; CAMB does not compute it")


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    raise Abstain("CAMB takes today's temperature as an input and has no method that returns the temperature at redshift z")


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    raise Abstain("CAMB has no method for the observed duration of an event at redshift z")
