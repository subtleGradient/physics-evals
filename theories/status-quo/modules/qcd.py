"""Quantum chromodynamics at tree level for jets in e+ e- annihilation (evals/particle, owner pk-qcd).

Quarks in the fundamental representation of SU(3), a spin-1 gluon in the adjoint.  The matrix elements are
computed from the Feynman rules in qcd_tree.py; the colour factors from the generators.  What is not
computed (the next order in the coupling, hadronization) is stated as an uncertainty of relative size
alpha_s(M_Z) C_A / pi, the generic size of a one-loop correction.
"""
import math

import numpy as np
from pe_theory import observable

import qcd_tree

COLOURS = 3
GLUON_SPIN = 1
GRID = 2000


def colour_factors():
    return qcd_tree.casimirs(qcd_tree.su_n_generators(COLOURS))


def truncation(ctx):
    """Relative size of the uncomputed next order."""
    return ctx.parameters["alpha_s_mz"] * colour_factors()[1] / math.pi


def mean_cos_ek(x1, spin, couplings=((1.0, 0.0, 1.0),)):
    """Mean of |x2 - x3| / x1 at fixed x1 over the three-parton density; couplings is a list of
    (g_v, g_a, weight) summed over."""
    edge = (np.arange(GRID) + 0.5) / GRID
    x2 = (1 - x1 / 2) + (x1 - (1 - x1 / 2)) * edge            # x2 from x3 = x2 up to x2 = x1, midpoints
    density = sum(weight * qcd_tree.three_jet_density(x1, x2, spin, g_v, g_a) for g_v, g_a, weight in couplings)
    cosine = (x2 - (2 - x1 - x2)) / x1
    return float(np.sum(density * cosine) / np.sum(density))


@observable("jets.three_jet_energy_sharing")
def three_jet_energy_sharing(inputs, ctx):
    # For a spin-1 gluon and massless quarks the vector and axial couplings give the same density, so the
    # centre-of-mass energy does not enter.
    values = np.array([mean_cos_ek(float(x1), GLUON_SPIN) for x1 in np.atleast_1d(inputs["x1_mean"])])
    return {"mean_cos_ek": values}, {"sigma": {"mean_cos_ek": truncation(ctx) * values}}


def colour_factor_answers(c_f, c_a, t_f, wanted):
    every = {"ca_over_cf": c_a / c_f, "tf_over_cf": t_f / c_f, "ca_over_2tf": c_a / (2 * t_f), "cf_over_2tf": c_f / (2 * t_f)}
    return {name: every[name] for name in wanted}


@observable("qcd.colour_factors")
def colour_factor_ratios(inputs, ctx):
    """SU(n) with the quarks in the fundamental representation, n the number of quark colours."""
    c_f, c_a, t_f = qcd_tree.casimirs(qcd_tree.su_n_generators(int(inputs["quark_colours"])))
    return colour_factor_answers(c_f, c_a, t_f, ctx.outputs)
