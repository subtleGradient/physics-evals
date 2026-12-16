"""Proton decay in minimal SU(5): the heavy gauge bosons turn two quarks into an antiquark and a lepton.

Postulates, continued from modules/unification.py:

  P1  one simple gauge group; its twelve extra gauge bosons (X, Y) carry both colour and weak charge and
      have a mass M of the order of the scale at which the couplings meet.  (Georgi and Glashow 1974.)
  P2  the meeting scale and the coupling there are the ones this row computes for its other cell: run
      the hypercharge and weak couplings from the Z mass with the Standard Model's content at two loops
      until they are equal.  No other number fixes M in this row.

Estimate (not a derivation from P1-P2: the hadronic matrix element, the short-distance enhancement and
the flavour structure are left out).  Exchange of a boson of mass M between quarks gives a four-fermion
interaction of strength g^2/M^2, and for a decaying particle of mass m_p dimensional analysis gives

    Gamma(p -> e+ pi0)  ~  alpha_GUT^2  m_p^5 / M^4

which is Eq. (33) of Nath and Fileviez Perez, hep-ph/0601023 (p.22 of the PDF), who use it for the
total width.  In the minimal model e+ pi0 is the characteristic mode (same review, p.144), so the total is
used for it here; that overstates the partial rate by the inverse branching fraction, a factor of a
few.  The review says of all such estimates that they are "accurate to no better than a factor of 10"
(p.145).  No uncertainty is returned: a factor of ten either way changes nothing in a verdict that is
missed by many orders of magnitude, and a Gaussian error bar of that size would hide the miss.

p -> mu+ pi0 needs the mixing of the fermion generations at the unification scale, which this row does
not compute: unanswered.

The scale matters as its fourth power.  This row's scale is where alpha_1 and alpha_2 meet (about 1e13
GeV); the estimates of the 1970s and 1980s fixed it from alpha and the strong coupling instead and got
a few 1e14 GeV, hence 1e29 to 1e31 years.  derivations/proton_lifetime_report.py prints both.  The
strong coupling is not used here because it is what this row is scored on predicting.
"""
import sys

from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp
import math


def unified_scale_and_coupling(ctx):
    """(M in GeV, alpha_GUT) from the row's own two-loop running (modules/unification.py)."""
    unification = sys.modules["theory_module_unification"]
    inputs = {"alpha_inverse_mz": ctx.parameters["alpha_inverse_mz"],
              "sin2_theta_w_mz": ctx.parameters["sin2_theta_w_mz"],
              "z_mass_gev": ctx.constants["m_Z"]}
    alpha_s, scale = unification.unified_alpha_s(inputs, ctx, two_loop=True)
    alpha = 1 / inputs["alpha_inverse_mz"]
    sine_squared = inputs["sin2_theta_w_mz"]
    start = [3 / 5 * (1 - sine_squared) / alpha, sine_squared / alpha, 1 / alpha_s]
    solution = solve_ivp(unification.slopes(unification.STANDARD_MODEL, True),
                         [math.log(inputs["z_mass_gev"]), math.log(scale)], start, rtol=1e-10, atol=1e-12)
    return scale, 1 / solution.y[0, -1]


def partial_rate_per_year(ctx):
    scale_gev, alpha_gut = unified_scale_and_coupling(ctx)
    constants = ctx.constants
    joule_per_gev = constants["eV"] * 1e9
    proton_gev = constants["m_p"] * constants["c"] ** 2 / joule_per_gev
    width_gev = alpha_gut ** 2 * proton_gev ** 5 / scale_gev ** 4
    return width_gev * joule_per_gev / constants["hbar"] * constants["julian_year"]


@observable("proton.decay_signal_events")
def signal_events(inputs, ctx):
    if inputs["decay_mode"] != "p -> e+ pi0":
        raise Abstain("out of scope: the branching fraction to this mode needs the mixing of the generations at the unification scale, which this row does not compute")
    return {"signal_events": partial_rate_per_year(ctx) * inputs["exposure_1e33_proton_years"] * 1e33}
