"""The speed of gravitational waves on the background of a quartic galileon.

Sakstein and Jain, arXiv:1710.05893, PDF p.3.  With x = (d phi/dt) / (H M_Pl):

    (c_T^2 - c^2) / c^2 = 4 c4 x^2 / (1 - 3 c4 x^2)                      (their Eq. 7)
    Omega_phi = c0 x^2 + x^2 / 6 + 15 c4 x^2 / 2                        (their Eq. 8)

The row declares the share of the cosmic energy density that the quartic term supplies,
u = 15 c4 x^2 / 2, so c4 x^2 = 2 u / 15 and the wave speed follows.
"""
import math

from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    quartic_density = ctx.parameters["quartic_share"] * ctx.parameters["omega_phi"]
    c4x2 = 2.0 * quartic_density / 15.0
    excess = 4.0 * c4x2 / (1.0 - 3.0 * c4x2)                 # c_T^2 / c^2 - 1
    return {"c_over_vgw_minus_1": 1.0 / math.sqrt(1.0 + excess) - 1.0}
