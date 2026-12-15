"""Exact levels of the Dirac equation in a point Coulomb field (Gordon and Darwin 1928).

    E(n, j) = m c^2 / sqrt(1 + (Z alpha)^2 / (n - delta)^2),
    delta = j + 1/2 - sqrt((j + 1/2)^2 - (Z alpha)^2)

The binding energy E - m c^2 is multiplied by mu / m_e (reduced mass mu), the
non-relativistic treatment of the nuclear motion.  Nothing depends on l.
"""
import math

from pe_theory import Abstain, observable


def binding_joule(ctx, inputs, n, j):
    """m c^2 - E, positive, for the level (n, j)."""
    z_alpha = inputs["nuclear_charge"] * ctx.constants["alpha"]
    k = j + 1 / 2
    if k <= z_alpha:
        raise Abstain("Z alpha exceeds j + 1/2: no bound solution for a point nucleus")
    f = 1 / math.sqrt(1 + z_alpha ** 2 / (n - k + math.sqrt(k * k - z_alpha ** 2)) ** 2)
    electron = ctx.constants["m_e"]
    nucleus = inputs["nuclear_mass_u"] * ctx.constants["m_u"]
    reduced = electron * nucleus / (electron + nucleus)
    return reduced * ctx.constants["c"] ** 2 * (1 - f)


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    joule = (binding_joule(ctx, inputs, inputs["ref_n"], inputs["ref_j"])
             - binding_joule(ctx, inputs, inputs["n"], inputs["j"]))
    return {"energy_cm1": joule / (ctx.constants["h"] * ctx.constants["c"]) / 100}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    if round(inputs["electrons"]) != 1:
        raise Abstain("the one-electron Dirac equation says nothing about the repulsion and correlation of two electrons")
    return {"ionization_energy_ev": binding_joule(ctx, inputs, inputs["n"], inputs["j"]) / ctx.constants["e"]}
