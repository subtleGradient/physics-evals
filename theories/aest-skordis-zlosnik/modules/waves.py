"""Gravitational waves in the Skordis-Zlosnik theory: the two cells it was built to pass.

arXiv:2007.00082, PDF p.2: among vector-scalar theories with fields {g, A} a subset was found "where the
tensor mode speed equals the speed of light in all situations, satisfying requirement (v)", and the
action is built from it.  There is one metric; matter, light and the tensor waves couple to it.
"""
from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """Light and tensor waves both travel on null paths of the one metric, whose two potentials are
    equal in the quasi-static limit (Psi = Phi, PDF p.3): both are delayed alike by the potential that
    moves matter, whatever produces it."""
    return {"gw_minus_light_delay_s": 0.0}
