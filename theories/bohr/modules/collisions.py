"""Bohr's postulates applied to an electron hitting an atom (Bohr 1915, on Franck and Hertz's experiment).

First postulate: the atom exists only in stationary states.  Second: a line of frequency nu is emitted
in a jump between two states whose energies differ by h nu.  So the normal state and the upper state of
the resonance line are h c / lambda apart, and an electron can hand the atom that energy and no smaller
one.  The maxima of the current are h c / (e lambda) apart.  The 1913 model cannot compute where the
line of mercury lies; the wavelength is an input.
"""
from pe_theory import observable


@observable("atom.collision_maxima_spacing")
def collision_maxima_spacing(inputs, ctx):
    constants = ctx.constants
    wavelength_m = inputs["resonance_line_air_wavelength_nm"] * 1e-9
    return {"maxima_spacing_volt": constants["h"] * constants["c"] / (constants["e"] * wavelength_m)}
