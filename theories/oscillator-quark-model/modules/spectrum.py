"""Quark and antiquark bound by a harmonic force, treated non-relativistically.

E = E0 + hbar omega (2 n + L): each unit of orbital angular momentum adds the same
energy, so along a family with L = J - 1 the MASSES (not their squares) are
equally spaced.  hbar omega and E0 are solved from the members given in the
question.
"""
import numpy as np
from pe_theory import observable


@observable("hadron.trajectory_mass")
def trajectory_mass(inputs, ctx):
    spins = np.asarray(inputs["known_spin"], dtype=float)
    masses = np.asarray(inputs["known_mass_mev"], dtype=float)
    spacing, offset = np.polyfit(spins, masses, 1)
    asked = np.atleast_1d(np.asarray(inputs["spin"], dtype=float))
    return {"mass_mev": offset + spacing * asked}
