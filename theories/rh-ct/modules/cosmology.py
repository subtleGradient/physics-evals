"""R_h = ct: linear expansion in flat space.  E(z) = 1 + z with Omega_k = 0, no shape parameter.

Line-of-sight and transverse distance (c/H0) ln(1 + z), luminosity distance (c/H0) (1 + z) ln(1 + z).
The expansion law is Milne's (theories/milne); the space is flat, where Milne's is open, and that
is the whole difference between the two on every distance: ln(1 + z) against sinh(ln(1 + z)).

The early universe.  With H = 1/t at all times the comoving distance a signal travels from the
beginning, integral of dt/a, diverges logarithmically: there is no finite sound horizon computed
the standard way.  The theory therefore declines the two questions that ask for one.
"""
import numpy as np
from pe_cosmology import Background, register
from pe_theory import Abstain, observable


def background(ctx):
    return Background(lambda z: 1 + z, omega_k=0.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"],
                      c_km_s=ctx.constants["c"] / 1000)


register(background)

@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """A Robertson-Walker expansion with photon number conserved stretches every wavelength with the scale
    factor, whatever a(t) is: a black body stays one and T(z) = T0 (1 + z).  No parameter."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


NO_RULER = ("with a(t) proportional to t at all times the comoving sound horizon, the integral of c_s dt / a from t = 0, "
            "diverges; the model has no ruler computed from a photon-baryon plasma")


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    raise Abstain(NO_RULER)


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    raise Abstain(NO_RULER)


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("the model has no inflationary epoch and states no primordial spectrum in the source implemented here")
