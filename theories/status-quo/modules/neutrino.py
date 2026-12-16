"""Neutrino oscillation in the status quo: three massive neutrinos with a unitary mixing matrix.

The Standard Model as written has massless neutrinos.  The status quo of today adds Dirac or
Majorana masses (the mechanism is not settled) and the PMNS matrix, with two mass-squared
splittings and three angles as free parameters fitted to the oscillation data.  Nothing here is
predicted: the answer is the declared fit, and the manifest says it restates the eval.
"""
from pe_theory import observable


@observable("neutrino.oscillation_parameters")
def oscillation_parameters(inputs, ctx):
    if inputs.get("ordering", "normal") != "normal":
        from pe_theory import Abstain
        raise Abstain("the declared parameters are those of the normal ordering")
    values = {"dm2_21_ev2": ctx.parameters["dm2_21_ev2"], "dm2_31_ev2": ctx.parameters["dm2_31_ev2"],
              "sin2_theta12": ctx.parameters["sin2_theta12"], "sin2_theta23": ctx.parameters["sin2_theta23"],
              "sin2_theta13": ctx.parameters["sin2_theta13"]}
    return {name: values[name] for name in ctx.outputs}
