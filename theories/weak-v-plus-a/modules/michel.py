"""Muon decay if the charged weak current were right-handed (V+A) for every lepton."""
from pe_theory import Abstain, observable

import four_fermion

V_PLUS_A = {("V", "R", "R"): 1}
MUON_POLARIZATION = -1      # muons from pion decay through a right-handed current have the opposite helicity


@observable("decay.michel_parameters")
def michel_parameters(inputs, ctx):
    if inputs["daughter"] not in ("e", "mu") or inputs["parent"] not in ("mu", "tau"):
        raise Abstain("only the leptonic decays of the muon and the tau have Michel parameters")
    values = four_fermion.michel(V_PLUS_A)
    # The eval defines the sign of xi * P by what is observed relative to the muon's flight direction:
    # both factors flip with the handedness of the current, so the product does not.
    values["xi_times_polarization"] = values["xi"] * MUON_POLARIZATION
    return {name: values[name] for name in ctx.outputs}
