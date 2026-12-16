"""Quarks of three colours bound by one neutral vector gluon: an abelian gauge theory of the strong force.

Every colour carries the same charge under a single U(1), so the gluon does not carry colour and does not
couple to itself.  The tree-level machinery is the status quo's, borrowed; this theory's own content is its
generator (the unit matrix on the three colours), from which the colour factors follow, and the absence of
every diagram in which a gluon radiates a gluon.
"""
import sys

import numpy as np
from pe_theory import Abstain, borrow, observable

tree = borrow("status-quo", "modules/qcd_tree.py")
sys.modules.setdefault("qcd_tree", tree)
sys.modules.setdefault("qcd_four_jet", borrow("status-quo", "modules/qcd_four_jet.py"))
machinery = borrow("status-quo", "modules/qcd.py", only=[])

COLOURS = 3
GLUON_SPIN = 1


def generators(colours=COLOURS):
    return np.array([np.eye(colours, dtype=complex)])


def colour_factors(colours=COLOURS):
    return tree.casimirs(generators(colours))


@observable("qcd.colour_factors")
def colour_factor_ratios(inputs, ctx):
    c_f, c_a, t_f = colour_factors(int(inputs["quark_colours"]))
    return machinery.colour_factor_answers(c_f, c_a, t_f, ctx.outputs)


@observable("jets.three_jet_energy_sharing")
def three_jet_energy_sharing(inputs, ctx):
    # one gluon radiated from a quark line: the same matrix element as in QCD, the colour factor is overall
    values = np.array([machinery.mean_cos_ek(float(x1), GLUON_SPIN) for x1 in np.atleast_1d(inputs["x1_mean"])])
    return {"mean_cos_ek": values}, {"sigma": {"mean_cos_ek": ctx.parameters["next_order_relative"] * values}}


@observable("jets.three_jet_fraction_scaling")
def three_jet_fraction_scaling(inputs, ctx):
    """Same lowest-order calculation as in QCD with this theory's colour factors: with C_A = 0 only the quark
    loops drive the coupling, and it grows with energy as the electric charge does."""
    fraction, sigma = machinery.scale_three_jet_fraction(inputs, colour_factors(), GLUON_SPIN, ctx.parameters["next_order_relative"])
    if np.any(fraction >= 1.0):
        raise Abstain("the one-loop coupling of the abelian theory diverges below this energy; the expansion gives no answer")
    return {"r3": fraction}, {"sigma": {"r3": sigma}}


@observable("jets.four_jet_angles")
def four_jet_angles(inputs, ctx):
    """Two gluons radiated by the quark line, with no ordering in colour and no three-gluon vertex, and a gluon
    that splits into any of the three colours of every flavour."""
    densities, errors = machinery.four_jet_angle_densities(inputs, colour_factors(int(inputs["quark_colours"])))
    return densities, {"sigma": errors}
