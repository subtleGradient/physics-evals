"""The expansion history of the Cosmic Defect theory (Tartaglia and Radicella, arXiv:0903.4096).

Eq. (32), p.15, with radiation neglected as the authors do for z < 2, and zeta = (1 + z)/a0:

    H^2  proportional to  3 (1 - zeta^2)^2 + psi zeta^3            (the integrand of Eq. 33, p.16)

The first term is the elastic energy of the strained continuum (bulk modulus B); expanded, it is a
constant, a curvature-like term in zeta^2 and a radiation-like term in zeta^4.  The second is
pressureless matter.  Space is flat (Sec. 4.2).  a0 and psi are the authors' fit to 307 supernovae
(Eq. 35), read from ctx.parameters.

The distance modulus and the BAO distance ratios need only this shape.  The paper's Hubble constant
is "64 +- 35 km/(s Mpc)" (p.17): no scale to speak of, so the two absolute observables are declined.
"""
import numpy as np
from pe_cosmology import Background, register
from pe_theory import Abstain, observable


def background(ctx):
    a0, psi = ctx.parameters["a0"], ctx.parameters["psi"]

    def square(zeta):
        return 3 * (1 - zeta ** 2) ** 2 + psi * zeta ** 3

    today = square(1 / a0)
    return Background(lambda z: np.sqrt(square((1 + np.asarray(z, dtype=float)) / a0) / today), omega_k=0.0)


register(background, observables=("cosmo.distance_modulus", "cosmo.bao"))

NO_SCALE = ("arXiv:0903.4096 p.17 gives H0 = 64 +- 35 km/s/Mpc and calls it a rough estimate: "
            "the theory as published does not fix the scale of the expansion rate")


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    raise Abstain(NO_SCALE)


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    raise Abstain(NO_SCALE)


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    """The model is a Robertson-Walker metric with z = a0/a - 1 (arXiv:0903.4096 p.14): intervals between
    signals are stretched by the same ratio of scale factors as wavelengths."""
    ratio = 1.0 + np.asarray(inputs["z"], dtype=float)
    answer = {"duration_ratio": ratio, "aging_rate": 1.0 / ratio}
    return {name: answer[name] for name in ctx.outputs}


@observable("galaxy.surface_brightness_dimming")
def surface_brightness_dimming(inputs, ctx):
    """Tolman: with conserved photons on null rays of a metric, the luminosity distance is (1 + z)^2 times the
    angular-diameter distance, so the bolometric surface brightness of a given object falls as (1 + z)^-4."""
    return {"sb_dimming_exponent": np.full(len(np.atleast_1d(inputs["z_high"])), 4.0)}
