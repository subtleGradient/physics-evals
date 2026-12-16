"""The evals of the thermal pack that come from the original literature (evals/thermal).

Black-body radiation in the status quo is a gas of photons in equilibrium: each mode of the cavity
(8 pi nu^2 / c^3 of them per unit volume and frequency, two polarizations) holds on average
1 / (exp(h nu / k T) - 1) quanta of energy h nu (Planck 1900; Bose 1924).  Everything below is an
integral or a maximum of that one function, computed here; no constant of nature is taken in.

    energy density          u = a T^4,      a = 8 pi^5 k^4 / (15 c^3 h^3)      (the integral of x^3/(e^x - 1) is pi^4/15)
    emissive power          sigma = a c / 4
    peak per unit wavelength  lambda_max T = b = h c / (beta k),  beta the root of  exp(-x) + x/5 = 1

So two measured numbers, sigma and b, fix the two constants:

    h / k = beta b / c,        k = a (h c / k)^3 c^3 ... = 15 a (beta b)^3 / (8 pi^5).

The gas constant per mol is R = N k, and the charge of a gram-equivalent is F = N e, so

    e = F k / R     in electromagnetic units,   e c   in electrostatic units,

and with a = 4 sigma / c the speed of light cancels:  e[esu] = 60 F sigma (beta b)^3 / (8 pi^5 R).
"""
import math

from pe_theory import Abstain, observable


def displacement_root():
    """The root of exp(-x) + x/5 = 1 other than zero (4.9651...), by fixed-point iteration x -> 5 (1 - exp(-x))."""
    x = 5.0
    for _ in range(60):
        x = 5.0 * (1.0 - math.exp(-x))
    return x


def bose_integral():
    """Integral of x^3 / (exp(x) - 1) over the positive axis: 6 zeta(4) = 6 sum 1/n^4 = pi^4 / 15."""
    return math.pi ** 4 / 15.0


@observable("radiation.elementary_charge_from_constants")
def elementary_charge_from_constants(inputs, ctx):
    stefan, displacement = inputs["stefan_constant_erg_cm2_s_k4"], inputs["wien_displacement_cm_k"]
    gas, faraday = inputs["gas_constant_erg_mol_k"], inputs["faraday_constant_emu_mol"]
    if min(stefan, displacement, gas, faraday) <= 0:
        raise Abstain("the four measured constants are positive")
    second_constant = displacement_root() * displacement                      # h c / k, cm K
    # k c = a c (hc/k)^3 / (8 pi I) with a c = 4 sigma and I the Bose integral; erg K^-1 times cm/s.
    boltzmann_times_c = 4.0 * stefan * second_constant ** 3 / (8.0 * math.pi * bose_integral())
    return {"elementary_charge_esu": faraday * boltzmann_times_c / gas}
