"""The Dirac-Milne universe (Benoit-Levy and Chardin, arXiv:1110.3054).

Postulates (pp. 1-2 of the PDF):

  D1  the universe holds equal amounts of matter and antimatter, in separate domains;
  D2  antimatter has a negative active gravitational mass, so that on scales larger than the domains
      the stress-energy tensor averages to zero;
  D3  general relativity.

Consequence (Eq. 3): T_mu_nu = 0  <=>  a(t) proportional to t and k = -1.  That is Milne's empty,
open, coasting universe, so the expansion history, and with it every distance, is the one of
theories/milne: E(z) = 1 + z, d_L = (c/H0) (1 + z) sinh[ln(1 + z)] (Eq. 23).  Those observables are
answered by theories/milne/modules/cosmology.py, borrowed whole, with the H0 fitted there.

What the paper adds to Milne and this module computes: the sound horizon (Sect. 6, p. 11).  Sound
is taken to start at the quark-gluon transition, T ~ 170 MeV, and to travel until matter and
antimatter separate at z_end ~ 3e4, at the speed c_s = c / sqrt(3 (1 + R)), R = 1.1e12 eta / (1 + z)
(Eq. 28 and the line after it).  With a(t) proportional to t, dt / a = d ln(1 + z) / H0, so

    chi_s = (c / H0) Int d ln(1 + z) / sqrt(3 (1 + R))
          = (c / H0) (2 / sqrt 3) [ asinh sqrt(x / K) ]  from x = 1 + z_end to x = 1 + z_QGP,   K = 1.1e12 eta,

with 1 + z_QGP = k T_QGP / (k T_cmb).  (The change of T (1 + z)^-1 when particle species annihilate
is neglected, as the paper's round numbers allow; it moves the logarithm by a few per cent.)  For
H0 = 70 km/s/Mpc this gives 42 Gpc, the number the paper prints (Eq. 29).  The angle of the acoustic
scale is then (Eqs. 27, 30)

    theta = chi_s / D_M(z*),   D_M = (c / H0) sinh[ln(1 + z*)],

in which H0 cancels.  The paper finds z* ~ 1040 for this universe and l_a = pi / theta ~ 160.

Baryon acoustic oscillations: the paper says (p. 11) that if they exist in this universe they are
"expected, at least in a first approximation, on the same scale as the sound horizon", much larger
than the standard 150 Mpc.  cosmo.bao_absolute is answered with that ruler.
"""
import math

import numpy as np
from pe_theory import Abstain, borrow, observable

milne = borrow("milne", "modules/cosmology.py")

BARYON_LOADING = 1.1e12          # R = 1.1e12 eta / (1 + z), as printed on p. 11 (3 rho_b / 4 rho_gamma for T_cmb today)


def sound_horizon_in_hubble_lengths(ctx, start_factor=1.0, end_factor=1.0):
    """chi_s H0 / c.  The two factors scale the temperature at which sound starts and 1 + z_end (for the stated uncertainty)."""
    p, c = ctx.parameters, ctx.constants
    x_start = start_factor * p["sound_start_temperature_mev"] * 1e6 * c["eV"] / (c["k_B"] * c["T_cmb"])
    x_end = end_factor * (1.0 + p["z_end"])
    k = BARYON_LOADING * p["baryon_to_photon"]
    return 2.0 / math.sqrt(3.0) * (math.asinh(math.sqrt(x_start / k)) - math.asinh(math.sqrt(x_end / k)))


def transverse(z):
    """D_M H0 / c for the open coasting universe: sinh[ln(1 + z)]."""
    z = np.asarray(z, dtype=float)
    return 0.5 * ((1.0 + z) - 1.0 / (1.0 + z))


def spread(function, ctx):
    """Half-range when the start temperature and 1 + z_end are each moved by a factor of two, in quadrature."""
    central = function(ctx)
    parts = [0.5 * np.abs(function(ctx, a, b) - function(ctx, 1.0 / a, 1.0 / b)) for a, b in ((2.0, 1.0), (1.0, 2.0))]
    return central, np.sqrt(parts[0] ** 2 + parts[1] ** 2)


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    z_star = ctx.parameters["z_last_scattering"]

    def angle(ctx, a=1.0, b=1.0):
        return 100.0 * sound_horizon_in_hubble_lengths(ctx, a, b) / transverse(z_star)

    central, sigma = spread(angle, ctx)
    return {"theta_star_100": float(central)}, {"sigma": {"theta_star_100": float(sigma)}}


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    z = np.asarray(inputs["z_eff"], dtype=float)
    d_m, d_h = transverse(z), 1.0 / (1.0 + z)
    d_v = np.cbrt(z * d_m ** 2 * d_h)
    by_name = {"DM_over_rd": d_m, "DH_over_rd": d_h, "DV_over_rd": d_v}
    distance = np.array([by_name[name][i] for i, name in enumerate(inputs["quantity"])])

    def ratio(ctx, a=1.0, b=1.0):
        return distance / sound_horizon_in_hubble_lengths(ctx, a, b)

    central, sigma = spread(ratio, ctx)
    return {"distance_over_rd": central}, {"sigma": {"distance_over_rd": sigma}}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("out of scope: the model has no inflation (the paper removes the need for it, p. 2) and computes no spectrum of perturbations; "
                  "structure formation 'has not been addressed' (p. 12)")


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("out of scope: the model has no vacuum energy and no acceleration to explain (Omega_M = 0, Omega_Lambda = 0; "
                  "arXiv:1110.3054 Eq. 22, p. 8); it declines rather than answer zero, as the eval asks")
