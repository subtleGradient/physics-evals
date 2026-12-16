"""Proton decay through the heavy gauge bosons of the unified group (dimension-six operators).

The same postulate that makes the three couplings one makes quarks and leptons members of one multiplet, and
the gauge bosons that connect them (mass M_X, the scale where the couplings meet) turn two quarks of a proton
into an antiquark and a positron.  The rate goes as

    Gamma(p -> e+ pi0)  ~  alpha_G^2 m_p^5 / M_X^4                (Nath and Fileviez Perez, hep-ph/0601023, Eq. 33)

with a coefficient that holds the hadronic matrix element and the running of the operator.  That coefficient is
not computed here.  It is taken from the same review as one benchmark (p.117 of the PDF: "the current estimate of
the GUT prediction is tau = 1.6 x 10^36 yr for values of alpha_G = 0.04 and M_X = 2 x 10^16 GeV"), declared as
three parameters of the manifest, and scaled:

    tau = tau_benchmark * (alpha_benchmark / alpha_G)^2 * (M_X / M_benchmark)^4.

M_X and alpha_G are this row's own: the scale at which the hypercharge and weak couplings given by the eval
meet under the row's running (modules/unification.py), and their common value there.

What is NOT computed: decay through the exchange of the coloured Higgs triplet's superpartner (dimension-five
operators, mainly p -> K+ antineutrino), which is the dominant mode of minimal supersymmetric SU(5) and the one
on which it is in trouble.  No eval here has that mode.

The muon mode needs the flavour structure of the heavy bosons' couplings, which these postulates do not fix:
the row abstains there.
"""
import math
import sys

from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp

UNIT_YEARS = 1e34                 # the eval's unit of time, from the name of its output


def unification_point(inputs, ctx):
    """(unification scale in GeV, unified coupling alpha_G) from this row's two-loop running."""
    running = sys.modules["theory_module_unification"]
    alpha_s, scale = running.unified_alpha_s(inputs, ctx, two_loop=True)
    alpha = 1 / inputs["alpha_inverse_mz"]
    sine_squared = inputs["sin2_theta_w_mz"]
    state = [3 / 5 * (1 - sine_squared) / alpha, sine_squared / alpha, 1 / alpha_s]
    threshold = ctx.parameters["superpartner_mass_scale_gev"]
    segments = [(inputs["z_mass_gev"], threshold, running.STANDARD_MODEL), (threshold, scale, running.MSSM)]
    for low, high, content in segments:
        solution = solve_ivp(running.slopes(content, True), [math.log(low), math.log(high)], state, rtol=1e-10, atol=1e-12)
        state = list(solution.y[:, -1])
    return scale, 1 / state[1]


@observable("decay.proton_partial_rate")
def proton_partial_rate(inputs, ctx):
    if inputs["decay_mode"] != "e+ pi0":
        raise Abstain("only p -> e+ pi0 is computed: other modes need the flavour structure of the heavy bosons' couplings, which these postulates do not fix")
    scale, coupling = unification_point(inputs, ctx)
    parameters = ctx.parameters
    lifetime_years = (parameters["benchmark_lifetime_years"] * (parameters["benchmark_alpha_gut"] / coupling) ** 2
                      * (scale / parameters["benchmark_gauge_boson_mass_gev"]) ** 4)
    return {"decays_per_proton_per_1e34_yr": UNIT_YEARS / lifetime_years}
