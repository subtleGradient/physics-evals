"""Gravity that moves, and the weak-field Yukawa term in the solar system."""
import math

from pe_theory import observable


def yukawa_excess(x):
    """1 - (1 + x) exp(-x) without cancellation: the series x^2/2 - x^3/3 + x^4/8 - x^5/30 for small x."""
    if x < 1e-2:
        return x * x / 2.0 - x ** 3 / 3.0 + x ** 4 / 8.0 - x ** 5 / 30.0
    return 1.0 - (1.0 + x) * math.exp(-x)


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Extra pull beyond G_N M / r^2: the Yukawa term g_N alpha [1 - (1 + mu r) exp(-mu r)]."""
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    mu_per_m = ctx.parameters["mu_mog_kpc"] / (1e3 * ctx.constants["pc"])
    return {"extra_acceleration_m_s2": newtonian * ctx.parameters["alpha_mog"] * yukawa_excess(mu_per_m * inputs["orbit_radius_m"])}


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Gravitational waves are the tensor waves of the metric and travel at c (Moffat 2016, cited from memory)."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """Waves and light on the null rays of the same metric: delayed alike, difference zero."""
    return {"gw_minus_light_delay_s": 0.0}
