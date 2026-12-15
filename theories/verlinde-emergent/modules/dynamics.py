"""The solar system in emergent gravity: inside the regime the theory excludes.

The point-mass law g = g_N + sqrt(a0 g_N) is stated for g_N < a0 = c H0 / 6 only.  At the planets
g_N exceeds a0 by five to eight orders of magnitude.  The theory therefore answers only where its
formula is claimed to hold and declines elsewhere.  (Extrapolated regardless, the additive term
would be sqrt(a0 g_N), about 8e-8 m/s^2 at Saturn; see the README.)
"""
from pe_theory import Abstain, observable

import medium


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    newton = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    if medium.outside_regime(newton, ctx):
        raise Abstain("outside the theory's stated regime: the apparent-dark-matter formula is claimed only for g_N < a0 = c H0 / 6 "
                      f"(Brouwer et al. 2021, Sect. 2.4), and here g_N / a0 = {newton / medium.acceleration_scale(ctx):.1e}")
    return {"extra_acceleration_m_s2": float(medium.point_mass_response(newton, ctx))}
