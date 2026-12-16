"""Wien's radiation law as the complete law of black-body radiation, with Einstein's reading of its constants.

Wien (1896): the energy density of black radiation per unit frequency is

    rho = alpha nu^3 exp(-beta nu / T).

Planck (1899) derived it from the entropy of a resonator and took alpha and beta for two new
universal constants.  Einstein (1905, sections 4 to 6) showed that radiation obeying this law has
the entropy of a gas of independent quanta of energy (R/N) beta nu.  Counting such quanta in the
modes of the cavity (8 pi nu^2 / c^3 per unit volume and frequency) with Boltzmann's weights gives
the law back with alpha = 8 pi k beta / c^3, k = R/N.  In today's letters: quanta h nu, h = k beta,
mean number per mode exp(-h nu / k T): photons with the statistics of a dilute classical gas.

Integrals and maxima of that function, computed here:

    energy density            u = a T^4,   a = 8 pi h (k/h)^4 * 6 / c^3 = 48 pi k^4 / (c^3 h^3)      (the integral of x^3 e^-x is 6)
    peak per unit wavelength  rho_lambda ~ lambda^-5 exp(-h c / (lambda k T))  is largest at  h c / (lambda k T) = 5,
                              so  lambda_max T = b = h c / (5 k)

Two measured numbers, sigma = a c / 4 and b, give  h c / k = 5 b  and  k = a (5 b)^3 / (48 pi);
then N = R / k and e = F / N as in any atomic theory.
"""
import math

from pe_theory import Abstain, observable

PEAK = 5.0            # maximum of x^5 exp(-x)
AREA = 6.0            # integral of x^3 exp(-x), 3!


@observable("radiation.elementary_charge_from_constants")
def elementary_charge_from_constants(inputs, ctx):
    stefan, displacement = inputs["stefan_constant_erg_cm2_s_k4"], inputs["wien_displacement_cm_k"]
    gas, faraday = inputs["gas_constant_erg_mol_k"], inputs["faraday_constant_emu_mol"]
    if min(stefan, displacement, gas, faraday) <= 0:
        raise Abstain("the four measured constants are positive")
    second_constant = PEAK * displacement                                     # h c / k, cm K
    boltzmann_times_c = 4.0 * stefan * second_constant ** 3 / (8.0 * math.pi * AREA)
    return {"elementary_charge_esu": faraday * boltzmann_times_c / gas}
