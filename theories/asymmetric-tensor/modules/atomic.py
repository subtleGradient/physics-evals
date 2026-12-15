"""Atomic statements of the manuscripts, implemented as written.

Sources (pinned), all in Continuum Mechanics/Cheat Sheet - Condensed.tex unless noted:

  shells            E_n = -Z^2 alpha^2 P_c V_tau / (2 n^2), with m_e c^2 = P_c V_tau      [L4026-L4030]
                    (also E_Ryd = (1/2) alpha^2 m_e c^2, Cavitation Mechanics L1131-L1133;
                    the Preprint, L2269, and the Lean theorem rydberg_energy_quantization,
                    FutureTargets.lean L586-L593, state only the scaling E_n ~ 1/n^2)
  1 -> 2            Delta E = (3/8) alpha^2 P_c V_tau ~ 1.6349e-18 J                      [L4039]
                    (the printed number is the value for the electron mass, not the
                    reduced mass, so no reduced mass is applied to one-electron levels)
  binding vs Z      E_bind(Z) = P_c V_tau (1 - sqrt(1 - (Z alpha)^2))                      [L4031]
  helium            V_He = [(Z - I_0)^2 + I_1^2 / (2 I_0)] alpha^2 V_tau, I_0 = 5/16,
                    I_1 = 3/16, evaluated "at Z = 2" and scaled by the reduced-mass factor
                    mu_M = (1 + m_e/M_alpha)^-1; first ionization energy
                    (1157/1280) mu_M alpha^2 P_c V_tau = 24.5932 eV                        [L4054-L4064]
  alpha             "reveals the classical definition of the fine structure constant":
                    alpha = e^2 / (4 pi epsilon_0 hbar c)                                  [L4468-L4476]

https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex

What is not stated and therefore not answered: any interval between levels of the same n
(fine structure, Lamb shift), two-electron ions other than helium (the closure is written
with the symbol Z and evaluated only at Z = 2), excited two-electron levels.

alpha, m_e and the SI electromagnetic constants are consumed as measured inputs, as in the
manuscripts, which insert alpha into the Coulomb force constant K_tau = alpha hbar c [L4021].
"""
import math

from pe_theory import Abstain, observable


def _rest_energy_joule(ctx):
    """P_c V_tau = m_e c^2 [L4026]."""
    return ctx.constants["m_e"] * ctx.constants["c"] ** 2


def _shell_binding_joule(ctx, z, n):
    """-E_n = Z^2 alpha^2 P_c V_tau / (2 n^2).   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4030"""
    return (z * ctx.constants["alpha"]) ** 2 * _rest_energy_joule(ctx) / (2 * n ** 2)


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    """E_n - E_ref from the shell formula.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4030"""
    n, reference = round(inputs["n"]), round(inputs["ref_n"])
    if n == reference:
        raise Abstain("the manuscripts give E_n as a function of n and Z only and state no interval within a shell")
    z = inputs["nuclear_charge"]
    joule = _shell_binding_joule(ctx, z, reference) - _shell_binding_joule(ctx, z, n)
    return {"energy_cm1": joule / (ctx.constants["h"] * ctx.constants["c"]) / 100}


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    z, n, electrons = inputs["nuclear_charge"], round(inputs["n"]), round(inputs["electrons"])
    if electrons == 1 and n == 1:
        # E_bind(Z) = P_c V_tau (1 - sqrt(1 - (Z alpha)^2)).   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4031
        joule = _rest_energy_joule(ctx) * (1 - math.sqrt(1 - (z * ctx.constants["alpha"]) ** 2))
    elif electrons == 1:
        joule = _shell_binding_joule(ctx, z, n)
    elif electrons == 2 and n == 1 and z == 2:
        # I_1,He = {[(Z - I_0)^2 + I_1^2/(2 I_0)] - Z^2/2} mu_M alpha^2 P_c V_tau at Z = 2.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4054-L4064
        monopole, dipole = 5 / 16, 3 / 16
        strain = (z - monopole) ** 2 + dipole ** 2 / (2 * monopole) - z ** 2 / 2
        reduced = 1 / (1 + ctx.constants["m_e"] / (inputs["nuclear_mass_u"] * ctx.constants["m_u"]))
        joule = strain * reduced * ctx.constants["alpha"] ** 2 * _rest_energy_joule(ctx)
    else:
        raise Abstain("the manuscripts evaluate the two-vortex closure at Z = 2 in the ground shell only")
    return {"ionization_energy_ev": joule / ctx.constants["e"]}


@observable("constants.alpha")
def alpha(inputs, ctx):
    """alpha = e^2 / (4 pi epsilon_0 hbar c).   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4468-L4476

    The manuscript equates its Coulomb force alpha hbar c / a_0^2 with the measured
    e^2 / (4 pi epsilon_0 a_0^2) and reads off alpha.  The SI value of epsilon_0 is itself
    obtained from the measured alpha, so the harness refuses this as circular.
    """
    constants = ctx.constants
    return {"alpha": constants["e"] ** 2 / (4 * math.pi * constants["epsilon_0"] * constants["hbar"] * constants["c"])}
