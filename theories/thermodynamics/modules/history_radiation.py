"""Black-body radiation in the status quo: a gas of photons in equilibrium (Planck's law).

The electromagnetic field in a cavity has 8 pi nu^2 / c^3 modes per unit volume and unit frequency.
Each mode is an oscillator whose energy comes in quanta h nu; in equilibrium at temperature T its mean
energy is h nu / (exp(h nu / kT) - 1).  The energy density per unit frequency is the product, and a
black surface emits c/4 of the energy density per unit area and time (isotropic radiation, cosine law).

Total emission.  With x = h nu / kT the power per unit area is

    (2 pi k^4 T^4 / (h^3 c^2)) * I,     I = integral of x^3 / (exp(x) - 1) from 0 to infinity.

Expanding 1/(exp(x) - 1) = sum over n >= 1 of exp(-n x) gives I = 6 * sum 1/n^4, summed below.

Peak.  Per unit wavelength the emitted power goes as lambda^-5 / (exp(y) - 1), y = h c / (lambda k T).
Setting the derivative to zero gives y = 5 (1 - exp(-y)), solved by iteration from y = 5.
"""
import math

from pe_theory import observable


def bose_integral():
    """Integral of x^3 / (e^x - 1) over the positive axis: 6 * zeta(4)."""
    return 6.0 * math.fsum(1.0 / n ** 4 for n in range(1, 20001))


def peak_root():
    y = 5.0
    for _ in range(60):
        y = 5.0 * (1.0 - math.exp(-y))
    return y


def emitted_power(temperature, constants, integral):
    h, k, c = constants["h"], constants["k_B"], constants["c"]
    return 2.0 * math.pi * (k * temperature) ** 4 / (h ** 3 * c ** 2) * integral


@observable("blackbody.radiation")
def blackbody(inputs, ctx):
    out = {}
    if "net_emitted_power_w_m2" in ctx.outputs:
        integral = bose_integral()
        out["net_emitted_power_w_m2"] = (emitted_power(inputs["hot_temperature_k"], ctx.constants, integral)
                                         - emitted_power(inputs["cold_temperature_k"], ctx.constants, integral))
    if "peak_wavelength_m" in ctx.outputs:
        h, k, c = ctx.constants["h"], ctx.constants["k_B"], ctx.constants["c"]
        out["peak_wavelength_m"] = h * c / (peak_root() * k * inputs["temperature_k"])
    return out
