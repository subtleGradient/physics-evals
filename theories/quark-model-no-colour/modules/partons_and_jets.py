"""What a proton made of quarks alone, with nothing binding them that could be radiated, says about
momentum sharing and jets.  Added for particle/parton-sums and the jet evals (additive; pk-qcd).

The model (see README): hadrons are made of point-like spin-1/2 quarks and of nothing else.

proton.parton_sums
    The quarks are the only constituents, so between them they carry all of the proton's momentum at any
    resolution: the fraction is 1 (the momentum sum rule of the quark-parton model).  A proton is
    up-up-down and holds no antiquarks, so the number of anti-down minus anti-up quarks is 0 in any range.

collider.three_jet_fraction
    With nothing to radiate, a quark pair produced in e+ e- annihilation gives two jets and never three:
    the fraction is 0 at every energy, whatever the reference measurement says.

qcd.colour_factors
    Not defined: the model has no force quantum.
"""
import numpy as np

from pe_theory import Abstain, observable


@observable("proton.parton_sums")
def parton_sums(inputs, ctx):
    available = {"quark_momentum_fraction": 1.0, "dbar_minus_ubar": 0.0}
    return {name: available[name] for name in ctx.outputs if name in available}


@observable("collider.three_jet_fraction")
def three_jet_fraction(inputs, ctx):
    return {"three_jet_percent": np.zeros(len(np.atleast_1d(inputs["sqrt_s_gev"])))}


@observable("qcd.colour_factors")
def colour_factors(inputs, ctx):
    raise Abstain("out of scope: the model has no force quantum, so no emission or splitting weights are defined")
