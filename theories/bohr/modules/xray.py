"""Bohr 1913 applied to the K-alpha X-ray line, with nothing added.

The line is read as the jump of one electron from the second orbit to the first in the field of the nucleus
alone: E = Ry Z^2 (1 - 1/4).  The other electrons of the atom are ignored (the 1913 theory has ring models for
them, none of which was worked out for this line), and the nucleus is taken as infinitely heavy (the question
gives no mass; the difference is below 5 parts in 100000).  Orbits of one n have one energy, so the K-alpha
doublet has no splitting.

Moseley's Z - 1 is not used here: it is a number chosen to fit the measured lines (row 'moseley').
"""
from pe_theory import observable


@observable("atom.k_alpha_xray")
def k_alpha(inputs, ctx):
    c = ctx.constants
    rydberg_ev = c["m_e"] * (c["c"] * c["alpha"]) ** 2 / 2 / c["e"]
    outputs = {}
    if "k_alpha1_ev" in ctx.outputs:
        outputs["k_alpha1_ev"] = rydberg_ev * inputs["nuclear_charge"] ** 2 * (1 - 1 / 4)
    if "k_alpha_splitting_ev" in ctx.outputs:
        outputs["k_alpha_splitting_ev"] = 0.0
    return outputs
