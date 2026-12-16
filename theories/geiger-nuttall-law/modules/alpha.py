"""The Geiger-Nuttall law in its modern textbook form: for alpha emitters,

    log10(half-life in seconds) = slope * Z_d / sqrt(Q in MeV) + intercept,

Z_d being the charge of the daughter.  Two numbers fitted to measured half-lives; no mechanism.
(Geiger and Nuttall's relation of 1911 was between the decay constant and the range of the alpha
particles within one radioactive series; the form above, one line for all even-even nuclei, came
after Gamow's theory showed why Z/sqrt(Q) is the right variable.)"""
import math

from pe_theory import Abstain, observable

KEV_PER_MEV = 1000.0
ALPHA_CHARGE = 2


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    q_mev = inputs["q_alpha_kev"] / KEV_PER_MEV
    if q_mev <= 0:
        raise Abstain("no alpha decay: the decay energy must be positive")
    daughter_charge = inputs["atomic_number"] - ALPHA_CHARGE
    exponent = ctx.parameters["slope"] * daughter_charge / math.sqrt(q_mev) + ctx.parameters["intercept"]
    if exponent > 300.0:
        raise Abstain("the half-life exceeds what a floating-point number holds")
    return {"alpha_half_life_s": 10.0 ** exponent}
