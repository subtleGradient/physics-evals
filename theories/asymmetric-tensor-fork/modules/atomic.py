"""The atom in the fork: the manuscripts' quantization conditions, carried through for every level (departure F4).

Cheat Sheet (C): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex

Kept from the manuscripts:
  rest energy       m_e c^2 = P_c V_tau                                              C#L4026
  conditions        circulation m v r = n hbar, force K_tau / r^2, K_tau = alpha hbar c   C#L4021-L4030
  ground binding    E_bind(Z) = P_c V_tau (1 - sqrt(1 - (Z alpha)^2))                C#L4031
  reduced mass      mu_M = (1 + m_e / M)^-1, used by the author for helium           C#L4054-L4064
  helium            [(Z - I_0)^2 + I_1^2 / (2 I_0)] alpha^2 P_c V_tau, I_0 = 5/16,
                    I_1 = 3/16                                                       C#L4054-L4064
  alpha, m_e        inputs, as in the manuscripts                                    C#L4468-L4476

Changed (F4).  The manuscripts print two inequivalent one-electron formulas: the shell formula
-Z^2 alpha^2 m_e c^2 / (2 n^2) (C#L4030) and the ground-level binding energy above (C#L4031), which
is larger by the fraction (Z alpha)^2 / 4.  The second is what the same two conditions give when the
inertia of the circulating medium grows as 1/alpha_s = 1/sqrt(1 - v^2/c^2), the factor the model
uses for every moving clock (postulate K3).  Sommerfeld (1916) carried exactly that through for
orbits with a radial and an azimuthal circulation number:

    E(n, k) = m c^2 / sqrt(1 + (Z alpha)^2 / (n - k + sqrt(k^2 - (Z alpha)^2))^2),

of which the author's formula is the case n = k = 1.  The fork adopts it for all levels, with
the azimuthal number k = j + 1/2 (an assignment, postulated: it is the one that makes the formula
agree with Dirac's, and this module's one-electron answers equal those of theories/dirac), and
multiplies the binding energy by the author's reduced-mass factor for every nucleus.

Consequences the fork owns: fine structure comes out; the levels nS1/2 and nP1/2 coincide, so the
Lamb shift is answered with zero and fails; nothing here knows the size of the nucleus.

The two-electron closure is kept as printed and is evaluated at the Z it is written with, not
only at Z = 2 (the author evaluates it for helium only).  Excited two-electron levels: no statement.
"""
import math

from pe_theory import Abstain, observable


def reduced_mass_factor(ctx, inputs):
    """mu_M = (1 + m_e / M)^-1.   C#L4054-L4064"""
    return 1 / (1 + ctx.constants["m_e"] / (inputs["nuclear_mass_u"] * ctx.constants["m_u"]))


def binding_joule(ctx, inputs, n, j):
    """m c^2 - E(n, k = j + 1/2), times the reduced-mass factor.  For n = 1, j = 1/2 this is C#L4031."""
    z_alpha = inputs["nuclear_charge"] * ctx.constants["alpha"]
    k = j + 1 / 2
    if k <= z_alpha:
        raise Abstain("Z alpha exceeds the azimuthal number: the orbit does not close")
    ratio = 1 / math.sqrt(1 + z_alpha ** 2 / (n - k + math.sqrt(k * k - z_alpha ** 2)) ** 2)
    return reduced_mass_factor(ctx, inputs) * ctx.constants["m_e"] * ctx.constants["c"] ** 2 * (1 - ratio)


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    joule = (binding_joule(ctx, inputs, inputs["ref_n"], inputs["ref_j"])
             - binding_joule(ctx, inputs, inputs["n"], inputs["j"]))
    return {"energy_cm1": joule / (ctx.constants["h"] * ctx.constants["c"]) / 100}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    z, n, electrons = inputs["nuclear_charge"], round(inputs["n"]), round(inputs["electrons"])
    if electrons == 1:
        joule = binding_joule(ctx, inputs, n, inputs["j"])
    elif electrons == 2 and n == 1:
        # I_1 = {[(Z - I_0)^2 + I_1^2/(2 I_0)] - Z^2/2} mu_M alpha^2 P_c V_tau.   C#L4054-L4064
        monopole, dipole = 5 / 16, 3 / 16
        strain = (z - monopole) ** 2 + dipole ** 2 / (2 * monopole) - z ** 2 / 2
        joule = strain * reduced_mass_factor(ctx, inputs) * ctx.constants["alpha"] ** 2 * ctx.constants["m_e"] * ctx.constants["c"] ** 2
    else:
        raise Abstain("the two-vortex closure of the manuscripts is for the ground shell; the fork adds nothing for excited two-electron levels")
    return {"ionization_energy_ev": joule / ctx.constants["e"]}
