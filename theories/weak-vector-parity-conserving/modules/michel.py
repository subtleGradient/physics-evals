"""Muon decay through a vector coupling that conserves parity (Fermi's form of 1934, charge-changing order)."""
from pe_theory import Abstain, observable

import four_fermion

# (e-bar gamma nu)(nu-bar gamma mu) with four-component fields: both chiralities of each charged lepton, equal weight.
VECTOR = {("V", electron, muon): 1 for electron in "LR" for muon in "LR"}


@observable("decay.michel_parameters")
def michel_parameters(inputs, ctx):
    if inputs["daughter"] not in ("e", "mu") or inputs["parent"] not in ("mu", "tau"):
        raise Abstain("only the leptonic decays of the muon and the tau have Michel parameters")
    values = four_fermion.michel(VECTOR)
    values["xi_times_polarization"] = values["xi"] * 0      # a parity-conserving interaction does not polarize the muon either
    wanted = list(ctx.outputs)
    if "delta" in wanted and values["delta"] is None:
        raise Abstain("out of scope: with no decay asymmetry (xi = 0) its energy dependence, delta, is undefined")
    return {name: values[name] for name in wanted}


@observable("decay.lepton_flavour_ratio")
def lepton_flavour_ratio(inputs, ctx):
    raise Abstain("out of scope: a vector current does not connect a pseudoscalar meson to the vacuum, so this theory has no "
                  "pi -> l nu or K -> l nu at all; it has no W or Z")
