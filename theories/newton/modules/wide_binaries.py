"""Newton: a pair of stars falling together in the field of the Galaxy.  Additive module (fixer-2, session 3, at the
request of the reviewer audit-rows-b: both wide-binary evals name this row under selected_for and it had no answer).

Chain (two lines).  Star 1 has acceleration a_1 = g_e + G m_2 (r_2 - r_1)/r^3 and star 2 has
a_2 = g_e - G m_1 (r_2 - r_1)/r^3, with g_e the pull of the Galaxy, the same for both when the pair is small
compared with the distance over which that pull changes.  Subtract: the relative acceleration is
-G (m_1 + m_2) (r_2 - r_1)/r^3, in which g_e does not appear.  (Newton states it as Corollary VI of the laws of
motion: bodies moved among themselves are not disturbed by equal accelerative forces along parallel lines; cited
from memory.)  So the acceleration that holds the pair is G M_total / r^2 whatever the external field, and the ratio
asked for is 1: 0 dex.

Not computed: the tide of the Galaxy across the pair (the part of g_e that differs between the two stars), of
relative size (r / 8 kpc) (g_e / g_N) and far below the errors at these separations.
"""
import numpy as np
from pe_theory import observable


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    count = np.atleast_1d(np.asarray(inputs["internal_newtonian_acceleration_m_s2"], dtype=float)).size
    return {"log10_acceleration_ratio": [0.0] * count}
