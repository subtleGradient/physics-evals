"""Collisions between electrons and gas molecules as Franck and Hertz pictured them in 1914.

An electron that meets a molecule is reflected without loss of energy as long as its energy is below
the ionization energy of the molecule.  Once it has that energy it ionizes the molecule and is left
with nothing.  In the tube, the current to the collector therefore drops each time the accelerating
voltage passes a whole multiple of the ionization potential, and the maxima are one ionization
potential apart.

The ionization energy is taken from the inputs (the limit of the spectral series).  The wavelength of
the resonance line plays no part in this picture.
"""
from pe_theory import observable


@observable("atom.collision_maxima_spacing")
def collision_maxima_spacing(inputs, ctx):
    return {"maxima_spacing_volt": 1.0 * inputs["ionization_energy_ev"]}
