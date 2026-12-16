"""Gravity that moves, in the fork.

Kept from the manuscripts: one wave operator and one speed c for the symmetric (gravitational) and the
antisymmetric (electromagnetic) part of the tensor,
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844

Departure F2.  The manuscripts give the field of one static body and no equation for a field that
changes; the extraction therefore abstains on binaries, on self-gravitating bodies and on preferred
frames.  The fork postulates that the symmetric part of the tensor obeys the generally covariant
second-order field equations in four dimensions.  By Lovelock's theorem those are Einstein's, and the
author's printed static line element (areal, alpha_s^2 = 1 - 2GM/(r c^2)) is already their solution
outside one body, so the static sector does not change.  The continuum's rest frame u_mu
(https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L172) is postulated not to enter these equations.
Everything that follows is general relativity's and is BORROWED from theories/status-quo, not derived
here: the quadrupole formula, the post-Keplerian relations, no Nordtvedt effect, a constant G, no
preferred frame, and the equal delay of gravitational waves and light in a potential.

The fork's own statement is the extra acceleration of the smooth yield law (F1) in the solar system.
"""
from pe_theory import borrow, observable

import medium

borrow("status-quo", "modules/dynamics.py", exclude=["gw.speed", "orbit.anomalous_acceleration"])


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Kept: "longitudinal volumetric strain (gravity) and transverse rotational strain (electromagnetism)
    are forced to propagate at the identical acoustic phase limit of the continuum (c)", P#L839-L844.
    Under F2 the radiating modes are the two transverse ones; their speed is the same c."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """F1 in the solar system: g - g_N = g_N / (exp(sqrt(g_N / a0)) - 1), which is below 1e-300 m/s^2 for
    every planet.  (The original answered zero because its switch is abrupt.)  Unlike the status quo the
    fork has no cosmological-constant term here: its expansion law (K5) is not Lambda-CDM's."""
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    return {"extra_acceleration_m_s2": float(medium.excess(newtonian, medium.yield_acceleration(ctx)))}
