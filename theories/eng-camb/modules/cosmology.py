"""CAMB answering the cosmology questions, with the status quo's two fitted numbers as its inputs.

CAMB has no parameter set of its own: it has to be told the densities and the Hubble constant.  To make
the row a check of theories/status-quo's implementation it is given the same two fitted numbers
(Omega_m and H0, declared in theory.yaml as copies) and the baryon density each eval supplies.  Everything
else is CAMB's: its recombination history (so the redshifts of last scattering and of the drag epoch are
computed and the ones in the request are ignored), its neutrinos (the library's default, one massive
neutrino of 0.06 eV; the status quo's are massless), its helium abundance from nucleosynthesis, its
integrals.
"""
import numpy as np
from pe_theory import observable, Abstain

try:
    import camb
except Exception as error:  # the virtualenv is absent
    camb = None
    _WHY = f"library not installed: camb ({type(error).__name__}); see docs/ENGINEERING.md"

_CACHE = {}


def _background(ctx, omega_b_h2=None):
    if camb is None:
        raise Abstain(_WHY)
    h = ctx.parameters["H0_km_s_mpc"] / 100.0
    if omega_b_h2 is None:
        omega_b_h2 = ctx.parameters["omega_b_h2_default"]
    key = (h, ctx.parameters["Omega_m"], omega_b_h2)
    if key not in _CACHE:
        parameters = camb.CAMBparams()
        parameters.set_cosmology(H0=100.0 * h, ombh2=omega_b_h2, omch2=0.1)       # first pass: learn the library's neutrino density
        omega_nu_h2 = float(parameters.omnuh2)
        cold = ctx.parameters["Omega_m"] * h * h - omega_b_h2 - omega_nu_h2       # Omega_m counts baryons, cold dark matter and the massive neutrino
        parameters = camb.CAMBparams()
        parameters.set_cosmology(H0=100.0 * h, ombh2=omega_b_h2, omch2=cold)
        _CACHE[key] = camb.get_background(parameters)
    return _CACHE[key]


def _modulus(results, inputs):
    z_cmb = np.asarray(inputs["z_cmb"], dtype=float)
    z_hel = np.asarray(inputs.get("z_hel", z_cmb), dtype=float)
    order = np.argsort(z_cmb)                                   # CAMB wants increasing redshifts
    transverse = np.empty_like(z_cmb)
    transverse[order] = (1.0 + z_cmb[order]) * results.angular_diameter_distance(z_cmb[order])
    return 5.0 * np.log10((1.0 + z_hel) * transverse) + 25.0    # megaparsecs to units of 10 pc


def _distances(results, inputs, ruler):
    z = np.asarray(inputs["z_eff"], dtype=float)
    names = inputs["quantity"]
    names = [names] * z.size if isinstance(names, str) else list(names)
    answer = []
    for redshift, name in zip(z, names):
        transverse = (1.0 + redshift) * float(results.angular_diameter_distance(redshift))
        radial = 299792.458 / float(results.hubble_parameter(redshift))           # c in km/s is exact (SI definition)
        if name == "DM_over_rd":
            answer.append(transverse / ruler)
        elif name == "DH_over_rd":
            answer.append(radial / ruler)
        elif name == "DV_over_rd":
            answer.append(float(np.cbrt(redshift * transverse ** 2 * radial)) / ruler)
        else:
            raise Abstain(f"out of scope: unknown distance {name}")
    return {"distance_over_rd": answer}


@observable("cosmo.distance_modulus")
def distance_modulus(inputs, ctx):
    return {"mu_mag": _modulus(_background(ctx), inputs)}


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    return {"mu_mag": _modulus(_background(ctx), inputs)}


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    results = _background(ctx)
    return {"H_km_s_Mpc": [float(results.hubble_parameter(z)) for z in np.atleast_1d(inputs["z"])]}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    results = _background(ctx)
    return {"T_K": results.Params.TCMB * (1.0 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.bao")
def bao(inputs, ctx):
    """Distances in megaparsecs: the evals of this observable profile the ruler, so only the shape is tested."""
    return _distances(_background(ctx), inputs, 1.0)


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    results = _background(ctx, inputs["omega_b_h2"])
    return _distances(results, inputs, results.get_derived_params()["rdrag"])


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    results = _background(ctx, inputs["omega_b_h2"])
    return {"theta_star_100": results.get_derived_params()["thetastar"]}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("out of scope: the tilt and the tensor ratio are inputs of CAMB (InitPower), not results")
