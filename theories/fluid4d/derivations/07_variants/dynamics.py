"""Variant solar-system cell for derivations/07_one_medium_attempt.py.  NOT part of the theory."""
from pe_theory import borrow, observable

import medium

relativity = borrow("status-quo", "modules/dynamics.py", exclude=["orbit.anomalous_acceleration"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    tension = relativity.anomalous_acceleration(inputs, ctx)["extra_acceleration_m_s2"]
    g_newton = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    response = g_newton * float(medium.response_excess(g_newton / medium.critical_acceleration(ctx), ctx))
    return {"extra_acceleration_m_s2": tension + response}
