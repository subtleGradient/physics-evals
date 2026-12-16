"""Rydberg's series formula (1890): the term of the m-th member of a series is N0 / (m + mu)^2.

N0 is one constant for all series of all elements, and mu is one number per series.  In today's labels the
term is the binding energy, m the principal quantum number n, and mu = -delta, the quantum defect.  The one
number is taken from the nearest member the question gives; the farther one is not used.  N0 is the Rydberg
energy, computed from the measured constants with the mass of the sodium ion (Rydberg found it from the
spectra themselves).
"""
import math

from pe_theory import Abstain, observable


def rydberg_ev(constants, atomic_mass_u):
    infinite = constants["m_e"] * (constants["c"] * constants["alpha"]) ** 2 / 2 / constants["e"]
    ion_mass = atomic_mass_u * constants["m_u"] - constants["m_e"]
    return infinite * ion_mass / (ion_mass + constants["m_e"])


@observable("atom.series_member_binding_energy")
def binding_energy(inputs, ctx):
    scale = rydberg_ev(ctx.constants, inputs["atomic_mass_u"]) * (inputs["nuclear_charge"] - inputs["core_electrons"]) ** 2
    defect = inputs["known_n_near"] - math.sqrt(scale / inputs["known_binding_ev_near"])
    return {"binding_energy_ev": scale / (inputs["n"] - defect) ** 2}


@observable("atom.valence_level_binding_energy")
def valence_level(inputs, ctx):
    raise Abstain("the series formula has one number per series that it cannot supply: it needs a measured member of the series, and none is given")
