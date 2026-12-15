"""Classical mechanics and the atom.

A point electron bound to a point nucleus by an inverse-square force has a Kepler orbit
for every negative energy: there are no discrete levels and no lowest one.  With
classical electrodynamics added, the orbiting charge radiates and spirals into the
nucleus in about 1e-11 s.  The theory therefore has no answer to "how far apart are two
levels" or "how much energy removes the electron from the ground level", and it says so.
"""
from pe_theory import Abstain, observable

REASON = ("classical mechanics gives a continuum of Kepler orbits and, with classical radiation, "
          "no stable atom: there are no levels to ask about")


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    raise Abstain(REASON)


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    raise Abstain(REASON)
