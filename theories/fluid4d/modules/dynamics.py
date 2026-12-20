"""The medium in the solar system, around an isolated Sun: its tension pushes, its response (P6) pulls.

The tension Lambda of the medium (modules/medium.py) is a uniform stress; in the weak field it adds the outward
acceleration Lambda c^2 r / 3 at distance r.  P6 adds the gravity of the dark density it gathers around the Sun,
g_N (nu - 1) = g_N exp(-sqrt(g_N / a0)) well inside the crossover: zero to machine precision at Saturn.  Both are
computed here from the row's own constants.  The quadrupole that P6 gives in the Galaxy's field is not negligible
and is in modules/galactic_field.py.  (Until 0.6 the tension term was read from the status quo's module.)
"""
from pe_theory import observable

import medium


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    # Sign convention of the eval: positive is toward the Sun.
    tension_push = medium.equilibrium_tension(ctx) * ctx.constants["c"] ** 2 * inputs["orbit_radius_m"] / 3.0
    g_newton = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    return {"extra_acceleration_m_s2": float(medium.excess(g_newton, ctx)) - tension_push}
