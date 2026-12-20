"""Radiation besides photons at last scattering: three neutrino species, as the Standard Model has them.

The status quo does not compute the number.  It carries N_eff = 3.046 as a postulated parameter
(observables.d/cosmology.yaml: three families, plus the small heating of the neutrinos during
electron-positron annihilation; a Standard-Model calculation that is not done in this repository,
the value being the one the Planck 2018 paper states in its abstract) and uses it for the sound
horizon.  It has no other radiation-like component, so that parameter is its answer here.
"""
from pe_theory import observable


@observable("cosmo.relativistic_species")
def relativistic_species(inputs, ctx):
    return {"n_eff": ctx.parameters["N_eff"]}
