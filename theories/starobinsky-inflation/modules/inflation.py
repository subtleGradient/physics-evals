"""Starobinsky's R + R^2 inflation: the spectral index and the tensor-to-scalar ratio.

Postulate: the gravitational action is  (M_P^2 / 2) [R + R^2 / (6 M^2)]  (Starobinsky 1980), the
simplest f(R) extension of general relativity.  A conformal transformation turns it into general
relativity plus one scalar field (the "scalaron") with the potential

    V(phi) = (3/4) M^2 M_P^2 (1 - exp(-x))^2,       x = sqrt(2/3) phi / M_P,

a textbook result used here and not re-derived.  Everything below follows from this potential in
the slow-roll approximation at first order, in units M_P = 1:

    epsilon = (1/2) (V'/V)^2 = (4/3) / (e^x - 1)^2
    eta     = V''/V          = (4/3) (2 - e^x) / (e^x - 1)^2
    N(x)    = int V/V' dphi  = (3/4) [(e^x - x) - (e^x_end - x_end)],     epsilon(x_end) = 1
    n_s = 1 - 6 epsilon + 2 eta,      r = 16 epsilon.

For large N these are the familiar n_s = 1 - 2/N and r = 12/N^2.  The mass M drops out of both
(it sets the amplitude, which no eval asks for).

The one number that is not derived is N, the number of e-folds of inflation left when the pivot
scale left the horizon.  It depends on how the universe reheated.  N = 55 at k = 0.05/Mpc is a
declared postulate, the middle of the conventional range 50 to 60; the half-range is propagated
into the stated sigma.  A mode with larger k leaves later: N(k) = N_ref - ln(k / k_ref).
"""
import math

from pe_theory import observable
from scipy.optimize import brentq

REFERENCE_PIVOT_PER_MPC = 0.05          # where N_ref is declared; the pivot of n_s in the Planck analysis


def efolds_primitive(x):
    return 0.75 * (math.exp(x) - x)


def field_at(efolds):
    """x = sqrt(2/3) phi / M_P at which 'efolds' e-folds of inflation remain."""
    x_end = math.log(1 + 2 / math.sqrt(3))              # epsilon = 1
    upper = math.log(4 * efolds / 3 + 10) + 2
    return brentq(lambda x: efolds_primitive(x) - efolds_primitive(x_end) - efolds, x_end, upper, xtol=1e-13)


def tilt_and_ratio(efolds):
    ex = math.exp(field_at(efolds))
    epsilon = 4 / 3 / (ex - 1) ** 2
    eta = 4 / 3 * (2 - ex) / (ex - 1) ** 2
    return {"n_s": 1 - 6 * epsilon + 2 * eta, "r": 16 * epsilon}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    reference, half_range = ctx.parameters["efolds_at_reference_pivot"], ctx.parameters["efolds_half_range"]
    efolds = reference - math.log(inputs["pivot_k_per_mpc"] / REFERENCE_PIVOT_PER_MPC)
    answer = tilt_and_ratio(efolds)
    few, many = tilt_and_ratio(efolds - half_range), tilt_and_ratio(efolds + half_range)
    sigma = {name: abs(many[name] - few[name]) / 2 for name in answer}
    return {name: answer[name] for name in ctx.outputs}, {"sigma": {name: sigma[name] for name in ctx.outputs}}
