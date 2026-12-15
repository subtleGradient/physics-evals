"""Bohr 1913.

One electron: circular orbits with angular momentum n h/2pi about the centre of mass
give E_n = -(1/2) mu c^2 (Z alpha)^2 / n^2, mu = m_e M / (m_e + M).  In the constants
of 1913 this is -2 pi^2 mu e^4 Z^2 / (h^2 n^2); alpha = e^2 / (4 pi epsilon_0 hbar c)
turns one into the other.  The level does not depend on l or j.

Two electrons, ground level: both electrons on the same circle at opposite ends of a
diameter.  Each is attracted by Z e and repelled by the other at twice the radius, so
the net central charge is Z - 1/4 and the energy is -2 (Z - 1/4)^2 Rydberg.

Two electrons, one excited: the outer electron moves on a Bohr orbit of quantum number
n around a nucleus whose charge is screened completely by the inner electron, so its
binding energy is (Z - 1)^2 Rydberg / n^2, the same for every l, spin and J.
"""
from pe_theory import Abstain, observable


def rydberg_joule(ctx, nuclear_mass_u):
    """(1/2) mu c^2 alpha^2 for the reduced mass mu."""
    electron = ctx.constants["m_e"]
    nucleus = nuclear_mass_u * ctx.constants["m_u"]
    reduced = electron * nucleus / (electron + nucleus)
    return reduced * (ctx.constants["c"] * ctx.constants["alpha"]) ** 2 / 2


def binding_joule(ctx, inputs, n):
    return rydberg_joule(ctx, inputs["nuclear_mass_u"]) * inputs["nuclear_charge"] ** 2 / n ** 2


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    joule = binding_joule(ctx, inputs, inputs["ref_n"]) - binding_joule(ctx, inputs, inputs["n"])
    return {"energy_cm1": joule / (ctx.constants["h"] * ctx.constants["c"]) / 100}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    electrons = round(inputs["electrons"])
    if electrons == 1:
        joule = binding_joule(ctx, inputs, inputs["n"])
    elif electrons == 2 and round(inputs["n"]) == 1:
        z = inputs["nuclear_charge"]
        joule = rydberg_joule(ctx, inputs["nuclear_mass_u"]) * (2 * (z - 1 / 4) ** 2 - z ** 2)
    elif electrons == 2:
        # outer electron on a Bohr orbit around the nucleus screened by the inner electron
        joule = rydberg_joule(ctx, inputs["nuclear_mass_u"]) * (inputs["nuclear_charge"] - 1) ** 2 / inputs["n"] ** 2
    else:
        raise Abstain("the 1913 model has no account of atoms with more than two electrons beyond ring models")
    return {"ionization_energy_ev": joule / ctx.constants["e"]}
