"""Internal dynamics of a wide binary in the field of the Galaxy.  Additive module (helper pk-decisive, session 3).

Newtonian limit of general relativity.  Two stars at x_1, x_2 in an external potential Phi_ext:

    x_1'' = -G m_2 (x_1 - x_2)/r^3 - grad Phi_ext(x_1),     x_2'' = +G m_1 (x_1 - x_2)/r^3 - grad Phi_ext(x_2).

Subtracting, with r = x_1 - x_2 and the external field expanded about the centre of the pair,

    r'' = -G (m_1 + m_2) r / r^3  -  (r . grad) grad Phi_ext  + ...

The uniform part of the external field cancels exactly (in general relativity this is the strong equivalence
principle: a freely falling system does not feel a uniform field).  What is left is the tide.  For a field of
strength g_e that varies over the distance R to the Galactic centre the tide is of order g_e r / R; for
r = 10 kAU and R = 8 kpc that is 6e-7 of g_e, about 1e-16 m/s^2, five orders below the internal acceleration
of the widest binaries asked about.  R is not among the inputs, so the tide is not computed; it is returned
as zero and named here.  Dark matter inside the orbit is neglected for the same reason of size (a smooth
halo contributes to the tide, not to the uniform field's cancellation).

    ratio of the binding acceleration to G M / r^2:  1,   log10: 0
"""
import numpy as np
from pe_theory import observable


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    # The uniform external field drops out of the relative motion: the ratio is 1 whatever the inputs are.
    count = np.size(np.asarray(inputs["internal_newtonian_acceleration_m_s2"], dtype=float))
    return {"log10_acceleration_ratio": np.zeros(count)}
