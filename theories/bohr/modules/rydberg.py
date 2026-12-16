"""Bohr's formula for the Rydberg frequency (1913, Part I): N = 2 pi^2 m e^4 / h^3, nucleus at rest.

Circular orbit: m v^2 / r = e^2 / r^2 and m v r = n h / (2 pi) give E_n = -2 pi^2 m e^4 / (n^2 h^2);
a jump between orbits emits the frequency (E_n2 - E_n1) / h.  With m = e / (e/m), and e/m converted
from electromagnetic to electrostatic units with the speed of light.
"""
import math

from pe_theory import observable


@observable("atom.rydberg_frequency")
def rydberg_frequency(inputs, ctx):
    charge = inputs["electron_charge_esu"]
    charge_to_mass = inputs["charge_to_mass_emu_per_g"] * ctx.constants["c"] * 100.0
    return {"rydberg_frequency_hz": 2.0 * math.pi ** 2 * charge ** 5 / (inputs["planck_constant_erg_s"] ** 3 * charge_to_mass)}
