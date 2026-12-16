"""Quarks of three colours bound by one neutral vector gluon: an abelian gauge theory of the strong force.

Every colour carries the same charge under a single U(1), so the gluon does not carry colour and does not
couple to itself.  The tree-level machinery is the status quo's, borrowed; this theory's own content is its
generator (the unit matrix on the three colours), from which the colour factors follow, and the absence of
every diagram in which a gluon radiates a gluon.
"""
import sys

import numpy as np
from pe_theory import borrow, observable

tree = borrow("status-quo", "modules/qcd_tree.py")
sys.modules.setdefault("qcd_tree", tree)
machinery = borrow("status-quo", "modules/qcd.py", only=[])

COLOURS = 3
GLUON_SPIN = 1


def generators():
    return np.array([np.eye(COLOURS, dtype=complex)])


def colour_factors():
    return tree.casimirs(generators())


@observable("jets.three_jet_energy_sharing")
def three_jet_energy_sharing(inputs, ctx):
    # one gluon radiated from a quark line: the same matrix element as in QCD, the colour factor is overall
    values = np.array([machinery.mean_cos_ek(float(x1), GLUON_SPIN) for x1 in np.atleast_1d(inputs["x1_mean"])])
    return {"mean_cos_ek": values}, {"sigma": {"mean_cos_ek": ctx.parameters["next_order_relative"] * values}}
