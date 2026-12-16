"""The energy-independent strong coupling: the null hypothesis of the jet-rate experiments.

Postulate: quarks radiate spin-1 quanta with a strength that does not depend on the energy of the
collision (a scale-invariant coupling).  Everything else about the radiation is as in lowest-order
perturbation theory.

Consequences.
  qcd.alpha_s_running          one constant at every scale; the constant is fitted (dev split of
                               particle/alpha-s-running), because the postulate does not give it.
  collider.three_jet_fraction  at a fixed jet resolution the fraction of three-jet events is the coupling
                               times a function of the resolution, so it is the same at every energy:
                               the answer is the reference measurement.  No uncertainty is stated; the
                               change of hadronisation with energy is outside the postulate.
  qcd.colour_factors           not addressed: the hypothesis is about the strength of the coupling, not
                               about the gauge group.
"""
import numpy as np

from pe_theory import Abstain, observable


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    scales = np.atleast_1d(np.asarray(inputs["scale_gev"], dtype=float))
    return {"alpha_s": np.full(len(scales), ctx.parameters["alpha_s_constant"])}, {"fitted": 1}


@observable("collider.three_jet_fraction")
def three_jet_fraction(inputs, ctx):
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    return {"three_jet_percent": np.full(len(energies), float(inputs["reference_three_jet_percent"]))}


@observable("qcd.colour_factors")
def colour_factors(inputs, ctx):
    raise Abstain("out of scope: the hypothesis fixes the strength of the coupling, not the gauge group")
