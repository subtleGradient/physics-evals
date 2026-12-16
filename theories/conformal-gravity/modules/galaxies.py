"""Galaxies in conformal gravity (Mannheim & Kazanas 1989; Mannheim & O'Brien 2012).

The static spherically symmetric solution of the fourth-order Bach equations gives, per unit mass and
per solar mass of source,

    V*(r) = -beta* c^2 / r + gamma* c^2 r / 2,        beta* = G M_sun / c^2,

and the matter outside a galaxy (the homogeneous universe seen from the galaxy's rest frame, and the
inhomogeneities in it) adds two global terms centred on the galaxy,

    V_global(r) = gamma_0 c^2 r / 2 - kappa c^2 r^2 / 2.

For an exponential disk of N* solar masses and scale length R0 the circular speed is (Mannheim 2006,
Eqs. 230-233; Mannheim & O'Brien 2012, Eq. 8; x = R / 2 R0, I and K modified Bessel functions)

    v^2(R) = v_Newton^2(R)                                  the beta* term: the SPARC Newtonian speeds
           + (N* gamma* c^2 R^2 / 2 R0) I1(x) K1(x)         the linear term of the galaxy's own stars and gas
           + gamma_0 c^2 R / 2 - kappa c^2 R^2 .            the global terms

The Newtonian part is taken as the eval's v_gas, v_disk, v_bulge at the adopted mass-to-light ratios
(beta* is exactly Newton's).  N* is the whole visible mass, stars and gas, and the gas is given the
stellar scale length for the linear term (the authors' fits do the same for most galaxies); at large R
the term tends to N* gamma* c^2 R / 2 whatever the distribution.  With calibration data one number per
galaxy is fitted, a common scale of the stellar mass-to-light ratios, as in theories/mond.

No dark matter, no number per galaxy without calibration.  The three constants gamma*, gamma_0 and
kappa are the authors' fit to 111 (2011) and 138 (2012) rotation curves, declared as fitted.
"""
import math

import numpy as np
from pe_theory import Abstain, observable
from scipy.optimize import minimize_scalar
from scipy.special import i1e, k1e


def kpc_m(ctx):
    return 1.0e3 * ctx.constants["pc"]


def solar_masses(inputs, stellar_scale=1.0):
    """N*: the visible mass in solar masses, stars at the adopted mass-to-light ratios times the fitted scale, plus gas."""
    disk = inputs["luminosity_1e9lsun"] - inputs["bulge_luminosity_1e9lsun"]
    stars = inputs["upsilon_disk"] * disk + inputs["upsilon_bulge"] * inputs["bulge_luminosity_1e9lsun"]
    gas = inputs["helium_factor"] * inputs["hi_mass_1e9msun"]
    return 1.0e9 * (stellar_scale * stars + gas)


def newtonian_speed_squared(inputs, stellar_scale=1.0):
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return (gas * np.abs(gas) + stellar_scale * stars) * 1.0e6              # (m/s)^2


def linear_term(radius_m, scale_length_m, n_star, ctx):
    """(N* gamma* c^2 R^2 / 2 R0) I1(R/2R0) K1(R/2R0): the linear potential of an exponential disk, (m/s)^2."""
    x = radius_m / (2.0 * scale_length_m)
    bessel = i1e(x) * k1e(x)                     # I1(x) K1(x), the exponential factors cancel
    return n_star * ctx.parameters["gamma_star_per_m"] * ctx.constants["c"] ** 2 * radius_m ** 2 / (2.0 * scale_length_m) * bessel


def global_terms(radius_m, ctx):
    c2 = ctx.constants["c"] ** 2
    return ctx.parameters["gamma_0_per_m"] * c2 * radius_m / 2.0 - ctx.parameters["kappa_per_m2"] * c2 * radius_m ** 2


def speed_squared(inputs, ctx, stellar_scale=1.0):
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * kpc_m(ctx)
    scale_length = inputs["disk_scale_length_kpc"] * kpc_m(ctx)
    return (newtonian_speed_squared(inputs, stellar_scale) + linear_term(radius, scale_length, solar_masses(inputs, stellar_scale), ctx)
            + global_terms(radius, ctx))


def speed_kms(inputs, ctx, stellar_scale=1.0):
    # Where the sum is negative (the -kappa R^2 term beyond the last bound orbit) there is no circular orbit: a token 1 km/s.
    return np.sqrt(np.maximum(speed_squared(inputs, ctx, stellar_scale), 1.0e6)) / 1.0e3


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        return {"v_circ_kms": speed_kms(inputs, ctx)}
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    sigma = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
    width = ctx.parameters["upsilon_scatter_dex"]

    def cost(log_scale):
        model = speed_kms(calibration["inputs"], ctx, 10.0 ** log_scale)
        return float(np.sum(((model - target) / sigma) ** 2) + (log_scale / width) ** 2)

    best = minimize_scalar(cost, bounds=(-5.0 * width, 5.0 * width), method="bounded", options={"xatol": 1e-6})
    return {"v_circ_kms": speed_kms(inputs, ctx, 10.0 ** best.x)}, {"fitted": 1}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """The same law at the outermost measured radius, from the Newtonian speed of the visible matter there."""
    radius = inputs["radius_outer_kpc"] * kpc_m(ctx)
    scale_length = inputs["disk_scale_length_kpc"] * kpc_m(ctx)
    n_star = inputs["stellar_mass_msun"] + inputs["gas_mass_msun"]
    squared = (inputs["v_baryon_outer_kms"] * 1.0e3) ** 2 + linear_term(radius, scale_length, n_star, ctx) + global_terms(radius, ctx)
    return {"v_flat_kms": math.sqrt(max(float(squared), 1.0e6)) / 1.0e3}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    raise Abstain("conformal gravity has no universal g_obs(g_bar): the extra pull depends on the galaxy's mass and on the radius separately")


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    raise Abstain("light bending by the linear potential is disputed in the literature (sign and size; Walker 1994, Edery & Paranjape 1998, Sultana & Kazanas 2010); no answer is stated here")


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    raise Abstain("as lensing.galaxy_acceleration: the deflection by the linear term is disputed")
