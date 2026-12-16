"""Tired light: the spectrum of the microwave background.  Additive module (helper pk-decisive, session 3).

Zwicky's hypothesis predates the discovery of the background and says nothing about it.  This module works
out what the row's postulates (modules/cosmology.py) give once two statements are added; it is OUR INFERENCE
(declared stated: false), and it is the textbook objection to tired light, not a prediction its author made.

From the row.  P2: a photon emitted at frequency nu_e arrives from distance l at nu_e exp(-H0 l / c), and
"nothing else happens to it".  P3 and the row's answer to cosmo.cmb_temperature: the radiation field has the
same temperature T_s everywhere and always.

Added.  (A1) A field that is to stay the same while every photon loses energy must be replenished: matter
at T_s emits and absorbs thermally, with one absorption length L at these frequencies.  (A2) The universe is
observed to be transparent at these frequencies at least to redshift z_t (parameter transparent_to_redshift),
so L is at least the distance to z_t: H0 L / c >= ln(1 + z_t).  The module takes the equality, the shortest
L allowed and the case most favourable to the row.

Then.  Photon numbers are conserved in a static space and there is no time dilation, so light emitted
with the Planck intensity B at nu_e = nu (1 + z) arrives with intensity B_{nu (1 + z)}(T_s) per unit
observed frequency.  Summing over optical depth tau along the line of sight, with 1 + z = (1 + z_t)^tau,

    I_nu = integral_0^inf d(tau) exp(-tau) B_{nu (1 + z_t)^tau}(T_s).

This is a mixture of Planck curves of different temperatures, each too bright for its temperature by
(1 + z)^3; it is not a Planck curve.  T_s is not the temperature the eval gives (that is the temperature of
the best-fitting Planck curve): T_s is found such that the Planck curve that best fits this mixture, by
least squares in the logarithm over the frequencies asked, has the temperature given.

A shorter absorption length would make the spectrum Planckian: for the 50 parts per million of FIRAS,
H0 L / c below about 1e-4, a universe opaque beyond about half a megaparsec at millimetre wavelengths,
which A2 excludes.
"""
import math

import numpy as np
from pe_theory import observable

KJY = 1e-23          # W m^-2 Hz^-1
DEPTH, DEPTH_WEIGHT = np.polynomial.laguerre.laggauss(120)


def planck(nu, temperature, constants):
    x = constants["h"] * nu / (constants["k_B"] * temperature)
    return 2.0 * constants["h"] * nu ** 3 / constants["c"] ** 2 * np.exp(-x) / (-np.expm1(-x))


def mixture(nu, source_temperature, stretch, constants):
    # (1 + z_t)^tau at the quadrature nodes; beyond exp(50) the Planck factor is zero to machine precision
    factors = np.exp(np.minimum(stretch * DEPTH, 50.0))
    return np.sum(DEPTH_WEIGHT[None, :] * planck(nu[:, None] * factors[None, :], source_temperature, constants), axis=1)


def fitted_planck_temperature(nu, spectrum, guess, constants):
    """Temperature of the Planck curve closest to 'spectrum' in the logarithm, with a free amplitude left out."""
    low, high = 0.05 * guess, 20.0 * guess

    def misfit(temperature):
        return float(np.sum((np.log(spectrum) - np.log(planck(nu, temperature, constants))) ** 2))

    ratio = (math.sqrt(5.0) - 1.0) / 2.0                            # golden-section search
    a, b = high - ratio * (high - low), low + ratio * (high - low)
    for _ in range(200):
        if misfit(a) < misfit(b):
            high, b = b, a
            a = high - ratio * (high - low)
        else:
            low, a = a, b
            b = low + ratio * (high - low)
    return 0.5 * (low + high)


@observable("cmb.monopole_spectrum")
def monopole_spectrum(inputs, ctx):
    constants = ctx.constants
    nu = 100.0 * constants["c"] * np.asarray(inputs["frequency_per_cm"], dtype=float)
    stretch = math.log1p(ctx.parameters["transparent_to_redshift"])
    wanted = inputs["temperature_K"]
    source = wanted
    for _ in range(40):                                             # T_s such that the best-fitting Planck curve has the given temperature
        source *= wanted / fitted_planck_temperature(nu, mixture(nu, source, stretch, constants), wanted, constants)
    return {"brightness_kjy_sr": mixture(nu, source, stretch, constants) / KJY}
