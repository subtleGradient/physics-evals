"""Wien's distribution law of 1896 for the black-body spectrum.

Energy density per unit wavelength: u = (8 pi h c / lambda^5) exp(-h c / (lambda k T)), that is, Planck's
law with exp(y) - 1 replaced by exp(y).  A black surface emits c/4 of the energy density.

Total emission.  With x = h nu / kT the power per unit area is (2 pi k^4 T^4 / (h^3 c^2)) times the
integral of x^3 exp(-x) over the positive axis, which is 3! = 6.

Peak.  lambda^-5 exp(-y) with y = h c / (lambda k T) is greatest where y = 5.
"""
import math

from pe_theory import observable


def emitted_power(temperature, constants):
    h, k, c = constants["h"], constants["k_B"], constants["c"]
    return 2.0 * math.pi * (k * temperature) ** 4 / (h ** 3 * c ** 2) * math.factorial(3)


@observable("blackbody.radiation")
def blackbody(inputs, ctx):
    out = {}
    if "net_emitted_power_w_m2" in ctx.outputs:
        cold = inputs["cold_temperature_k"]
        out["net_emitted_power_w_m2"] = emitted_power(inputs["hot_temperature_k"], ctx.constants) - (
            emitted_power(cold, ctx.constants) if cold > 0 else 0.0)
    if "peak_wavelength_m" in ctx.outputs:
        h, k, c = ctx.constants["h"], ctx.constants["k_B"], ctx.constants["c"]
        out["peak_wavelength_m"] = h * c / (5.0 * k * inputs["temperature_k"])
    return out
