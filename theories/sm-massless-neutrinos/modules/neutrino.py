"""Massless neutrinos: no splittings; mixing angles without meaning."""
from pe_theory import Abstain, observable


@observable("neutrino.oscillation_parameters")
def oscillation_parameters(inputs, ctx):
    if "dm2_21_ev2" not in ctx.outputs:
        raise Abstain("with three massless neutrinos a mixing matrix has no observable effect; the angles are not defined")
    return {name: 0.0 for name in ctx.outputs}
