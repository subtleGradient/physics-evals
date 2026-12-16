"""The Geiger-Nuttall law as one straight line: log10 T = a + b log10 Q.  Two fitted numbers, no mechanism."""
import math

from pe_theory import Abstain, observable


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    q_mev = inputs["Q_alpha_MeV"]
    if q_mev <= 0:
        raise Abstain("the law relates period and energy of emitted alpha particles; with no energy released there is no particle")
    p = ctx.parameters
    value = p["gn_intercept"] + p["gn_slope"] * math.log10(q_mev)
    return {"log10_alpha_half_life_s": value}, {"sigma": {"log10_alpha_half_life_s": p["gn_sigma_dex"]}}
