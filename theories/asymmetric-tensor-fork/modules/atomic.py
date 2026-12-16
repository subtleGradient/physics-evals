"""The atom in the fork: the manuscripts' formulas as printed, with the author's reduced-mass factor on every atom (F4).

Cheat Sheet (C): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex

Kept from the manuscripts:
  rest energy       m_e c^2 = P_c V_tau                                              C#L4026
  shells            E_n = -Z^2 alpha^2 P_c V_tau / (2 n^2)                           C#L4026-L4030
  ground binding    E_bind(Z) = P_c V_tau (1 - sqrt(1 - (Z alpha)^2))                C#L4031
  helium            [(Z - I_0)^2 + I_1^2 / (2 I_0)] alpha^2 P_c V_tau, I_0 = 5/16,
                    I_1 = 3/16, times mu_M = (1 + m_e / M)^-1                        C#L4054-L4064
  alpha, m_e        inputs, as in the manuscripts                                    C#L4468-L4476

Changed (F4), and this is all of it: the reduced-mass factor mu_M, which the author applies to helium,
multiplies every binding energy, for every nucleus.  The printed one-electron numbers are
infinite-nuclear-mass values; the two-body problem of the manuscripts' own helium treatment says they
should not be.

Not done, and why.  The printed ground-level formula is the n = 1 case of the relativistic level formula
of Sommerfeld (1916) and of Dirac's equation (Gordon, Darwin 1928).  A first version of this fork used
that formula for every level with the assignment k = j + 1/2.  The independent review pointed out that
the assignment is Dirac's (a circulation model has no spin and Sommerfeld's k is orbital), so those
answers were theories/dirac's, not the fork's.  They were removed.  The fork therefore states, as the
manuscripts do, nothing about intervals within a shell: fine structure and the Lamb shift are out of
scope, and the two printed one-electron formulas remain inequivalent at the relative order (Z alpha)^2.

The two-electron closure is kept as printed and is evaluated at the Z it is written with, not only at
Z = 2 (the author evaluates it for helium only).  Excited two-electron levels: no statement.
"""
import math

from pe_theory import Abstain, observable


def rest_energy_joule(ctx, inputs):
    """mu_M P_c V_tau = m_e c^2 / (1 + m_e / M).   C#L4026, C#L4054-L4064"""
    reduced = 1 / (1 + ctx.constants["m_e"] / (inputs["nuclear_mass_u"] * ctx.constants["m_u"]))
    return reduced * ctx.constants["m_e"] * ctx.constants["c"] ** 2


def shell_binding_joule(ctx, inputs, n):
    """-E_n = Z^2 alpha^2 P_c V_tau / (2 n^2), times the reduced-mass factor.   C#L4030"""
    return (inputs["nuclear_charge"] * ctx.constants["alpha"]) ** 2 * rest_energy_joule(ctx, inputs) / (2 * n ** 2)


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    n, reference = round(inputs["n"]), round(inputs["ref_n"])
    if n == reference:
        raise Abstain("the manuscripts give E_n as a function of n and Z only; the fork adds no statement about intervals within a shell")
    joule = shell_binding_joule(ctx, inputs, reference) - shell_binding_joule(ctx, inputs, n)
    return {"energy_cm1": joule / (ctx.constants["h"] * ctx.constants["c"]) / 100}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    z, n, electrons = inputs["nuclear_charge"], round(inputs["n"]), round(inputs["electrons"])
    if electrons == 1 and n == 1:
        # E_bind(Z) = P_c V_tau (1 - sqrt(1 - (Z alpha)^2)), the formula the manuscript labels as the binding energy.   C#L4031
        joule = rest_energy_joule(ctx, inputs) * (1 - math.sqrt(1 - (z * ctx.constants["alpha"]) ** 2))
    elif electrons == 1:
        joule = shell_binding_joule(ctx, inputs, n)
    elif electrons == 2 and n == 1:
        # I_1 = {[(Z - I_0)^2 + I_1^2/(2 I_0)] - Z^2/2} mu_M alpha^2 P_c V_tau.   C#L4054-L4064
        monopole, dipole = 5 / 16, 3 / 16
        strain = (z - monopole) ** 2 + dipole ** 2 / (2 * monopole) - z ** 2 / 2
        joule = strain * ctx.constants["alpha"] ** 2 * rest_energy_joule(ctx, inputs)
    else:
        raise Abstain("the two-vortex closure of the manuscripts is for the ground shell; the fork adds nothing for excited two-electron levels")
    return {"ionization_energy_ev": joule / ctx.constants["e"]}
