"""Meson families of rising spin: straight Regge trajectories.  Additive module; owner: pk-hadrons.

Not a calculation from QCD.  The rule that the squared masses of a family are
linear in the spin (Chew and Frautschi 1961-62; the spectrum of a relativistic
rotating string) is adopted as a postulate of the status quo's phenomenology.
The line is put through the members given in the question; no parameter of
the theory enters.
"""
import numpy as np
from pe_theory import observable


@observable("hadron.trajectory_mass")
def trajectory_mass(inputs, ctx):
    spins = np.asarray(inputs["known_spin"], dtype=float)
    squared = np.asarray(inputs["known_mass_mev"], dtype=float) ** 2
    slope, intercept = np.polyfit(spins, squared, 1)
    asked = np.atleast_1d(np.asarray(inputs["spin"], dtype=float))
    return {"mass_mev": np.sqrt(intercept + slope * asked)}
