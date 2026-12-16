"""Rayleigh's law as the spectrum of the sky background.  Additive module (helper pk-decisive, session 3).

The row's law (modules/radiation.py): every mode of the field carries kT.  With 2 nu^2 / c^2 modes per unit
area, time, frequency and solid angle,

    I_nu = 2 nu^2 k T / c^2,

at the temperature the eval gives.  Nothing about the universe is added.
"""
import numpy as np
from pe_theory import observable

KJY = 1e-23          # W m^-2 Hz^-1


@observable("cmb.monopole_spectrum")
def monopole_spectrum(inputs, ctx):
    k, c = ctx.constants["k_B"], ctx.constants["c"]
    nu = 100.0 * c * np.asarray(inputs["frequency_per_cm"], dtype=float)
    return {"brightness_kjy_sr": 2.0 * nu ** 2 * k * inputs["temperature_K"] / c ** 2 / KJY}
