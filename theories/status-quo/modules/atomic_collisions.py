"""Electrons in a vapour: the spacing of the maxima of the collector current (Franck and Hertz).

An atom in its normal state has discrete excited levels.  An electron that hits it either keeps its
energy (an elastic collision: the atom is thousands of times heavier) or hands over the energy of one
level.  The level from which the resonance line is emitted lies h nu = h c / lambda above the normal
state.  An electron that has fallen through V volts has the energy e V, so it can excite that level once
V reaches h c / (e lambda); it is then left with almost nothing and cannot climb the retarding voltage, and
the collector current drops.  At twice that voltage it can do so twice, and so on: the maxima are

    h c / (e lambda)

apart.  The series limit (the ionization energy) does not enter: the electron has lost its energy to
the lower level long before it could ionize.

Adopted, not computed: that near threshold the level of the resonance line is the one excited most
often (mercury has a metastable level 0.2 eV below it and another 0.6 eV above; the choice is a matter
of collision cross sections).  The wavelength is given in air and used as a vacuum wavelength; the
difference, 3 parts in 10,000, is returned as the uncertainty.
"""
from pe_theory import observable

AIR_SHARE = 3e-4


@observable("atom.collision_maxima_spacing")
def collision_maxima_spacing(inputs, ctx):
    constants = ctx.constants
    wavelength_m = inputs["resonance_line_air_wavelength_nm"] * 1e-9
    volts = constants["h"] * constants["c"] / (constants["e"] * wavelength_m)
    return {"maxima_spacing_volt": volts}, {"sigma": {"maxima_spacing_volt": AIR_SHARE * volts}}
