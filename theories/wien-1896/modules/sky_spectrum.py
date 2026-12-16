"""Wien's law as the spectrum of the sky background.  Additive module (helper pk-decisive, session 3).

The row's law (modules/radiation.py): Planck's spectrum with exp(y) - 1 replaced by exp(y), y = h nu / kT.
As an intensity per unit frequency,

    I_nu = (2 h nu^3 / c^2) exp(-h nu / kT),

at the temperature the eval gives.  Nothing about the universe is added: the question is put to the
radiation law alone, as a cavity at that temperature.
"""
import numpy as np
from pe_theory import observable

KJY = 1e-23          # W m^-2 Hz^-1


@observable("cmb.monopole_spectrum")
def monopole_spectrum(inputs, ctx):
    h, k, c = ctx.constants["h"], ctx.constants["k_B"], ctx.constants["c"]
    nu = 100.0 * c * np.asarray(inputs["frequency_per_cm"], dtype=float)
    return {"brightness_kjy_sr": 2.0 * h * nu ** 3 / c ** 2 * np.exp(-h * nu / (k * inputs["temperature_K"])) / KJY}
