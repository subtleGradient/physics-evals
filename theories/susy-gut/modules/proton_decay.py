"""Proton decay to e+ pi0 in supersymmetric grand unification: exchange of the heavy gauge bosons only.

Added by pk-limits (session 3).  The same estimate, with the same caveats, as theories/su5-gut/modules/proton_decay.py,
so that the two grand-unified rows are treated alike:

  P1  the X and Y gauge bosons of the unified group have a mass M of the order of the scale at which the
      three couplings meet;
  P2  that scale and the coupling there are the ones this row computes for its other cell (two-loop
      running with the Standard Model's content below the superpartner scale and the MSSM's above);
  est Gamma(p -> e+ pi0) ~ alpha_GUT^2 m_p^5 / M^4 : Nath and Fileviez Perez, hep-ph/0601023, Eq. (33),
      p.22 of the PDF; a dimensional estimate, adopted, good to a factor of ten by the review's own word
      (p.145).  No uncertainty is returned (as for su5-gut).

What this does NOT answer.  In supersymmetric SU(5) the proton decays mainly through the exchange of
the coloured partners of the Higgs (dimension-five operators), to a kaon and an antineutrino; the review
singles that mode out for the minimal supersymmetric model (p.144) and the theory's known difficulty is
there.  The eval asks for e+ pi0 and mu+ pi0 only; no measurement of K+ nu-bar with counts is on this
machine.  A pass in this cell is therefore not the theory surviving proton decay.  mu+ pi0 is unanswered.
"""
import math
import sys

from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp


def unified_scale_and_coupling(ctx):
    """(M in GeV, alpha_GUT) from the row's own two-loop running (modules/unification.py)."""
    unification = sys.modules["theory_module_unification"]
    inputs = {"alpha_inverse_mz": ctx.parameters["alpha_inverse_mz"],
              "sin2_theta_w_mz": ctx.parameters["sin2_theta_w_mz"],
              "z_mass_gev": ctx.constants["m_Z"]}
    alpha_s, scale = unification.unified_alpha_s(inputs, ctx, two_loop=True)
    alpha = 1 / inputs["alpha_inverse_mz"]
    sine_squared = inputs["sin2_theta_w_mz"]
    state = [3 / 5 * (1 - sine_squared) / alpha, sine_squared / alpha, 1 / alpha_s]
    threshold = ctx.parameters["superpartner_mass_scale_gev"]
    for low, high, content in ((inputs["z_mass_gev"], threshold, unification.STANDARD_MODEL), (threshold, scale, unification.MSSM)):
        solution = solve_ivp(unification.slopes(content, True), [math.log(low), math.log(high)], state, rtol=1e-10, atol=1e-12)
        state = list(solution.y[:, -1])
    return scale, 1 / state[0]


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
