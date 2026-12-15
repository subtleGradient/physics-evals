"""Modified dynamics with the simple interpolating function, near an isolated point mass.

    mu(g / a0) g = g_N ,     mu(x) = x / (1 + x)     =>     g^2 = g_N (g + a0)

The positive root is g = [g_N + sqrt(g_N^2 + 4 a0 g_N)] / 2.  Deep in the Newtonian regime
g = g_N + a0 - a0^2/g_N + ...: the correction does not fall off with the strength of the field.
The field of the Galaxy at the Sun (the external-field effect) is not included; to first order in
a0/g_N it does not change the spherical part.
"""
import math

from pe_theory import observable


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    a0 = ctx.parameters["a0_m_s2"]
    # g - g_N written without cancellation: 2 a0 g_N / (g_N + sqrt(g_N^2 + 4 a0 g_N)).
    return {"extra_acceleration_m_s2": 2.0 * a0 * newtonian / (newtonian + math.sqrt(newtonian ** 2 + 4.0 * a0 * newtonian))}
