"""Tribimaximal mixing: sin^2 theta12 = 1/3, sin^2 theta23 = 1/2, sin^2 theta13 = 0."""
from pe_theory import Abstain, observable


@observable("neutrino.oscillation_parameters")
def oscillation_parameters(inputs, ctx):
    if "sin2_theta12" not in ctx.outputs:
        raise Abstain("the pattern fixes the mixing matrix, not the masses")
    values = {"sin2_theta12": 1.0 / 3.0, "sin2_theta23": 1.0 / 2.0, "sin2_theta13": 0.0}
    return {name: values[name] for name in ctx.outputs}
