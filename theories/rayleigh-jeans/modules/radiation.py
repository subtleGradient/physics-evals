"""Classical equipartition for the electromagnetic field (Rayleigh 1900, Jeans 1905).

Modes per unit volume and wavelength: 8 pi / lambda^4.  Mean energy of each: kT.  Energy density per
unit wavelength: 8 pi k T / lambda^4.  The integral over all wavelengths diverges at the short end
as 1 / lambda^3, so the total emission of a black body at any temperature above zero is infinite,
and the spectrum rises without limit toward zero wavelength: there is no maximum.

The protocol needs finite numbers.  'Infinite' is returned as the largest float and 'zero
wavelength' as the smallest positive float.
"""
import sys

from pe_theory import observable


@observable("blackbody.radiation")
def blackbody(inputs, ctx):
    out = {}
    if "net_emitted_power_w_m2" in ctx.outputs:
        out["net_emitted_power_w_m2"] = sys.float_info.max if inputs["hot_temperature_k"] > inputs["cold_temperature_k"] else 0.0
    if "peak_wavelength_m" in ctx.outputs:
        out["peak_wavelength_m"] = sys.float_info.min
    return out
