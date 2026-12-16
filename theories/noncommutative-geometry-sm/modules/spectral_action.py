"""The three predictions of the spectral Standard Model (Chamseddine, Connes and Marcolli, hep-th/0610241, Sec. 5).

The spectral action on the product of space-time with a finite noncommutative space gives the Standard Model's
Lagrangian with three relations among its couplings, imposed at the unification scale Lambda (p.4):

  1. g_2^2 = g_3^2 = (5/3) g_1^2                       (Eq. 4.10, p.52: the relation of grand unified theories)
  2. lambda(Lambda) = 4 lambda-tilde = (4/3) g_3^2     (Eqs. 5.6 and 5.10, p.53-54: the Higgs quartic coupling)
  3. sum over fermions of Yukawa^2 = 4 g^2             (Eq. 5.26, p.57; top only: y_t = (2/sqrt 3) g, Eq. 5.27)

Between Lambda and the Z mass the couplings run with the one-loop equations the paper prints, assuming no new
particles in between (the "big desert"):

    d g_i / dt   = b_i g_i^3 / (16 pi^2),      b = (41/6, -19/6, -7)                               (Eq. 5.2)
    d y_t / dt   = [ (9/2) y_t^3 - (17/12 g_1^2 + 9/4 g_2^2 + 8 g_3^2) y_t ] / (16 pi^2)           (Eq. 5.9)
    d lambda/dt  = lambda gamma + (12 lambda^2 + B) / (8 pi^2)                                     (Eq. 5.13)
    gamma = (12 y_t^2 - 9 g_2^2 - 3 g_1^2) / (16 pi^2),   B = (3/16)(3 g_2^4 + 2 g_1^2 g_2^2 + g_1^4) - 3 y_t^4   (Eq. 5.14)

with t = log(mu / M_Z).  Masses: m_H = sqrt(2 lambda) v and m_top = y_t v / sqrt 2 with v = 2 M_W / g_2 (Eqs. 5.15, 5.24).

Higgs mass (this module's scored cell).  The paper's "lambda(M_Z) ~ 0.241 and a Higgs mass of the order of 170 GeV"
(p.55) is reproduced when the top Yukawa coupling at the Z mass is the one of the measured top mass, not the one
relation 3 predicts; the module does the same and so consumes m_t.  Remark 5.1 (p.55-56) replaces the factor 4/3
of relation 2 by 1 when the tau neutrino's Yukawa coupling is as large as the top's, "around 168 GeV"; the theory
does not fix that coupling, and half the difference between the two boundary values is returned as the theory's
own uncertainty.

Strong coupling from unification.  Relation 1 with the one-loop running fixes alpha_s(M_Z) from the other two
couplings.  The paper itself says the three do not meet (p.53).

Proton decay.  The gauge group is the Standard Model's; there are no bosons connecting quarks to leptons, and the
Lagrangian is the Standard Model's with neutrino masses (Theorem 4.3).  Baryon number is conserved as in the
Standard Model: zero.

The top-mass relation 3 is evaluated by top_mass_from_relation() and reported in the README; it is not offered as
an answer, because this row takes the measured top mass as an input of its Higgs cell.
"""
import math

from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

ONE_LOOP_GAUGE = (41 / 6, -19 / 6, -7)                 # Eq. 5.2, hypercharge not rescaled
TOP_YUKAWA_GAUGE = (17 / 12, 9 / 4, 8)                 # Eq. 5.9
LOOP = 1 / (16 * math.pi ** 2)
QUARTIC_AT_UNIFICATION = {"top only": 4 / 3, "top and tau neutrino": 1.0}        # lambda / g_3^2: Eq. 5.10 and Remark 5.1
TOP_YUKAWA_AT_UNIFICATION = {"top only": 2 / math.sqrt(3), "top and tau neutrino": 1.0}   # y_t / g: Eqs. 5.28 and 5.29


def slopes(t, state):
    g1, g2, g3, top, quartic = state
    gauge = [LOOP * b * g ** 3 for b, g in zip(ONE_LOOP_GAUGE, (g1, g2, g3))]
    a, b, c = TOP_YUKAWA_GAUGE
    d_top = LOOP * (9 / 2 * top ** 3 - (a * g1 ** 2 + b * g2 ** 2 + c * g3 ** 2) * top)
    gamma = LOOP * (12 * top ** 2 - 9 * g2 ** 2 - 3 * g1 ** 2)
    box = 3 / 16 * (3 * g2 ** 4 + 2 * g1 ** 2 * g2 ** 2 + g1 ** 4) - 3 * top ** 4
    return gauge + [d_top, quartic * gamma + (12 * quartic ** 2 + box) / (8 * math.pi ** 2)]


def run(state, t_from, t_to):
    return list(solve_ivp(slopes, [t_from, t_to], state, rtol=1e-9, atol=1e-12).y[:, -1])


def setting(ctx):
    p = ctx.parameters
    gauge = [p["g1_mz"], p["g2_mz"], p["g3_mz"]]
    span = math.log(p["unification_scale_gev"] / ctx.constants["m_Z"])
    vev = 2 * ctx.constants["m_W"] / p["g2_mz"]
    return gauge, span, vev


def higgs_mass(ctx, case):
    """Relation 2 at Lambda, run down with the top Yukawa coupling of the measured top mass (as the paper does)."""
    gauge, span, vev = setting(ctx)
    top_at_z = math.sqrt(2) * ctx.constants["m_t"] / vev
    strong_at_unification = run(gauge + [top_at_z, 0.0], 0.0, span)[2]
    wanted = QUARTIC_AT_UNIFICATION[case] * strong_at_unification ** 2
    smallest, largest = 0.01, 1.0
    quartic_at_z = brentq(lambda trial: run(gauge + [top_at_z, trial], 0.0, span)[4] - wanted, smallest, largest, xtol=1e-9)
    return math.sqrt(2 * quartic_at_z) * vev


def top_mass_from_relation(ctx, case):
    """Relation 3 at Lambda run down (not offered as an answer; see the module docstring)."""
    gauge, span, vev = setting(ctx)
    at_unification = run(gauge + [0.0, 0.0], 0.0, span)
    top = TOP_YUKAWA_AT_UNIFICATION[case] * at_unification[2]
    return run(at_unification[:3] + [top, 0.0], span, 0.0)[3] * vev / math.sqrt(2)


@observable("particle.mass")
def mass(inputs, ctx):
    if inputs["particle"] != "H":
        raise Abstain("only the Higgs mass follows from the spectral action's boundary conditions in this implementation; the W, Z and lepton masses are inputs")
    main, corrected = higgs_mass(ctx, "top only"), higgs_mass(ctx, "top and tau neutrino")
    return {"mass_gev": main}, {"sigma": {"mass_gev": abs(main - corrected) / 2}}


@observable("unification.alpha_s")
def alpha_s_from_unification(inputs, ctx):
    """Relation 1 with the one-loop running of Eq. 5.3 (written for the SU(5)-normalized hypercharge coupling)."""
    alpha = 1 / inputs["alpha_inverse_mz"]
    sine_squared = inputs["sin2_theta_w_mz"]
    inverse_1 = 3 / 5 * (1 - sine_squared) / alpha
    inverse_2 = sine_squared / alpha
    b1, b2, b3 = 3 / 5 * ONE_LOOP_GAUGE[0], ONE_LOOP_GAUGE[1], ONE_LOOP_GAUGE[2]
    span = 2 * math.pi * (inverse_1 - inverse_2) / (b1 - b2)          # log(Lambda / M_Z) at which alpha_1 = alpha_2
    inverse_unified = inverse_1 - b1 * span / (2 * math.pi)
    return {"alpha_s_mz": 1 / (inverse_unified + b3 * span / (2 * math.pi))}


@observable("decay.proton_partial_rate")
def proton_partial_rate(inputs, ctx):
    return {"decays_per_proton_per_1e34_yr": 0.0}
