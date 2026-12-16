"""The Dirac-Milne universe (Benoit-Levy and Chardin, arXiv:1110.3054).

Expansion: the scale factor is linear in time, H = H0 (1 + z), and space is open with curvature parameter
one.  Distances are those of the empty Friedmann model, as in theories/milne.

Acoustic scale (Sec. 6).  The angle of the first peak is theta = chi_s(z*) / d_A(z*) (Eq. 27), with the
comoving sound horizon (Eq. 28)

    chi_s = integral c_s dt / a,      c_s = c / sqrt(3 (1 + R)),      R = K / (1 + z),  K = 1.1e12 eta   (p.11).

With a linear scale factor dt / a = dz / (H0 (1 + z)), so with u = 1 + z

    chi_s H0 / c = integral du / sqrt(3 u (u + K)) = (2 / sqrt 3) [asinh sqrt(u / K)]  from u* to u_onset.

The integral diverges logarithmically at early times; the paper starts it where sound is first generated,
at the quark-gluon-plasma transition, T ~ 170 MeV (p.11), that is 1 + z = T / T_cmb.  The comoving transverse
distance of the open empty model is (c/H0) sinh(ln(1 + z)).  The eval's theta_star_100 is 100 chi_s / D_M.
The question's baryon density (omega_b_h2) is not used: the model has its own, through eta.
"""
import math

import numpy as np
from pe_cosmology import Background, register
from pe_theory import observable


def background(ctx):
    return Background(lambda z: 1 + np.asarray(z, dtype=float), omega_k=1.0)


register(background, observables=("cosmo.distance_modulus", "cosmo.bao"))


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    ratio = 1.0 + np.asarray(inputs["z"], dtype=float)
    answer = {"duration_ratio": ratio, "aging_rate": 1.0 / ratio}
    return {name: answer[name] for name in ctx.outputs}


@observable("cosmo.cmb_acoustic_scale")
def acoustic_scale(inputs, ctx):
    loading = ctx.parameters["sound_loading_coefficient"] * ctx.parameters["eta_baryon_to_photon"]
    onset_kelvin = ctx.parameters["T_sound_onset_MeV"] * 1e6 * ctx.constants["eV"] / ctx.constants["k_B"]
    u_onset, u_star = onset_kelvin / ctx.constants["T_cmb"], 1.0 + float(np.ravel(inputs["z_star"])[0])
    horizon = 2 / math.sqrt(3) * (math.asinh(math.sqrt(u_onset / loading)) - math.asinh(math.sqrt(u_star / loading)))
    transverse = math.sinh(math.log(u_star))
    return {"theta_star_100": 100.0 * horizon / transverse}


@observable("galaxy.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """Tolman: with conserved photons on null rays of a metric, the luminosity distance is (1 + z)^2 times the
    angular-diameter distance, so the bolometric surface brightness of a given object falls as (1 + z)^-4."""
    return {"sb_dimming_exponent": np.full(len(np.atleast_1d(inputs["z_high"])), 4.0)}
