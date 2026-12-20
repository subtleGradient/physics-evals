"""The top and Higgs masses from two conditions at the Planck scale.

Postulate (Froggatt and Nielsen 1996, the "multiple-point principle"): the Higgs potential of the
Standard Model has a second minimum at the Planck scale, degenerate with the one we live in.  For
a field value that large this means that the quartic coupling and its slope both vanish there:

    lambda(M_Planck) = 0,        beta_lambda(M_Planck) = 0.

The asymptotic-safety scenario of Shaposhnikov and Wetterich (2010) arrives at the same two
conditions from a gravitational fixed point; theories/asymptotic-safety uses the first with the
measured top mass to predict the Higgs mass.  Here both are imposed and NEITHER mass is an input:
two conditions fix the two unknown couplings, the top Yukawa and the Higgs quartic.

Everything is computed with the routines of modules/standard_model_running.py (copied in turn 5 from
theories/asymptotic-safety/modules/higgs.py, which this row borrowed until then): two-loop Standard-Model running of g', g2, g3, y_t, lambda; couplings at the low
scale from alpha, G_F, m_Z and alpha_s(M_Z); the top pole mass from the running mass by the
three-loop QCD relation; tree-level matching of lambda.  That module's solve(top pole mass) imposes
lambda(M_Planck) = 0 and returns the slope there; this module varies the top mass until the slope
vanishes too.

Stated uncertainty.  Top mass: the change with alpha_s(M_Z) by its error; the change when the
conditions are imposed at the reduced Planck mass instead; the last QCD term kept in the mass
relation; and the electroweak correction to the top Yukawa matching, which is not computed and is
taken as alpha/(4 pi sin^2 theta_W) of the mass.  Higgs mass: the same, plus the matching of lambda
(scale variation, as in the lender's module).
"""
import math

import pathlib
import sys

from pe_theory import Abstain, observable
from scipy.optimize import brentq

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import standard_model_running as lender      # noqa: E402  (same directory; registers nothing)

LIGHTEST_GEV, HEAVIEST_GEV = 160.0, 185.0          # bracket of the top pole mass for the root search (the lender's routine
#                                                    brackets lambda for Higgs masses of 78 to 156 GeV, which limits it)


def critical_masses(ctx, alpha_mz, boundary_gev):
    """(top pole mass, Higgs mass, Higgs mass matched at half and twice the scale) in GeV."""
    def slope(top_pole):
        return lender.solve(ctx, top_pole, alpha_mz, boundary_gev)[3]
    if slope(LIGHTEST_GEV) * slope(HEAVIEST_GEV) > 0:
        raise Abstain("the slope of lambda does not vanish at the boundary for any top mass in the bracket")
    top = brentq(slope, LIGHTEST_GEV, HEAVIEST_GEV, xtol=1e-6)
    higgs, low_scale, high_scale, _, _ = lender.solve(ctx, top, alpha_mz, boundary_gev)
    return top, higgs, low_scale, high_scale


def prediction(ctx):
    """{"t": (mass, sigma, parts), "H": (mass, sigma, parts)}."""
    p, c = ctx.parameters, ctx.constants
    alpha_mz, planck = p["alpha_s_mz"], lender.planck_mass_gev(ctx)
    top, higgs, low_scale, high_scale = critical_masses(ctx, alpha_mz, planck)
    top_alpha, higgs_alpha, _, _ = critical_masses(ctx, alpha_mz + p["alpha_s_mz_sigma"], planck)
    top_reduced, higgs_reduced, _, _ = critical_masses(ctx, alpha_mz, planck / math.sqrt(8 * math.pi))
    running = lender.running_top_mass(top, alpha_mz, c["m_Z"], p["qcd_pole_mass_three_loop"])
    a = lender.alpha_s_five_flavours(running, alpha_mz, c["m_Z"]) / math.pi
    product = math.pi * c["alpha"] / (math.sqrt(2) * c["G_F"] * c["m_Z"] ** 2)
    sine_squared = (1 - math.sqrt(1 - 4 * product)) / 2
    top_parts = {"alpha_s": abs(top_alpha - top), "boundary scale": abs(top_reduced - top),
                 "last QCD term of the mass relation": p["qcd_pole_mass_three_loop"] * a ** 3 * running,
                 "electroweak matching (not computed)": c["alpha"] / (4 * math.pi * sine_squared) * top}
    higgs_parts = {"matching of lambda": abs(low_scale - high_scale) / 2, "alpha_s": abs(higgs_alpha - higgs),
                   "boundary scale": abs(higgs_reduced - higgs)}
    # The Higgs mass moves by about two GeV per GeV of the top mass: carry the top's matching terms over.
    step = 0.5
    per_gev = abs(lender.solve(ctx, top + step, alpha_mz, planck)[0] - higgs) / step
    higgs_parts["top matching terms"] = per_gev * math.hypot(top_parts["last QCD term of the mass relation"],
                                                              top_parts["electroweak matching (not computed)"])
    quadrature = lambda parts: math.sqrt(sum(value ** 2 for value in parts.values()))      # noqa: E731
    return {"t": (top, quadrature(top_parts), top_parts), "H": (higgs, quadrature(higgs_parts), higgs_parts)}


@observable("particle.mass")
def particle_mass(inputs, ctx):
    if inputs["particle"] not in ("t", "H"):
        raise Abstain("the two conditions fix the top and Higgs masses only")
    mass, sigma, _ = prediction(ctx)[inputs["particle"]]
    return {"mass_gev": mass}, {"sigma": {"mass_gev": sigma}}
