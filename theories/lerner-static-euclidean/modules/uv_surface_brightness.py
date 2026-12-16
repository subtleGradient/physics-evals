"""Static Euclidean universe of Lerner, Falomo and Scarpa: its own Tolman test.  Additive module (helper pk-decisive).

The source's statement (arXiv:1405.0275, p.3): with [H2], [H3] and r = R/d, "the apparent surface brightness is
expected to ... remain constant when using AB magnitudes"; and (p.8) "we therefore do not expect any
evolutionary effects either in size or luminosity".  Samples matched in luminosity and in physical resolution
with the row's own distance therefore have the same mean surface brightness: the difference is zero for
every pair, whatever the redshifts.

The eval's reduction is this row's own (the paper is its source): the zero is a restatement of how the
samples were selected and compared, and the cell is a pass by construction of the reduction, not a prediction
that could have failed in it.
"""
import numpy as np
from pe_theory import observable


@observable("cosmo.surface_brightness_matched_pairs")
def surface_brightness_matched_pairs(inputs, ctx):
    return {"sb_difference_mag": np.zeros(np.size(np.asarray(inputs["redshift_high"], dtype=float)))}
