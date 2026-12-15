"""Newtonian gravity where gravity would have to move: it does not.

The force between two bodies depends on where they are now.  Nothing propagates, nothing is
radiated, and there is no frame but absolute space, in which the law holds as written.
"""
import math

from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Action at a distance: a change in the source is felt everywhere at the same absolute time.
    The signal takes no time, so c/v - 1 = -1 exactly (Laplace's bound from the Moon's motion
    was already v > 7e6 c)."""
    return {"c_over_vgw_minus_1": -1.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The law is the inverse square and nothing else (Principia III, Props. 1-8)."""
    return {"extra_acceleration_m_s2": 0.0}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """Two point masses under the inverse-square law conserve energy and angular momentum; the
    orbit is a fixed ellipse and its period does not change, whatever the masses are.  (The
    periastron advance among the inputs is itself something this theory cannot produce for point
    masses; the question asked is the decay, and the answer does not depend on it.)"""
    return {"orbital_period_derivative": 0.0}


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    """Periastron: closed ellipse, no advance.  Clock term: absolute time, no dilation and no redshift.
    Propagation delay: Newton's gravitation says nothing about light; with the corpuscular hypothesis
    this theory uses elsewhere, a corpuscle moves at c (1 + G m / (r c^2)) near the companion and arrives
    early, -(G m_B / c^3) ln(...) where general relativity has +2 (G m_B / c^3) ln(...): a range of
    -G m_B / (2 c^3), with m_B from Kepler's third law (a = c x (1 + R) / sin i, G M = n^2 a^3)."""
    n = 2.0 * math.pi / (inputs["orbital_period_d"] * ctx.constants["day"])
    total_s = n * n * (inputs["projected_semi_major_axis_s"] * (1.0 + inputs["mass_ratio"]) / inputs["shapiro_shape"]) ** 3
    values = {"periastron_advance_deg_per_yr": 0.0, "einstein_delay_s": 0.0,
              "shapiro_range_s": -total_s / (1.0 + inputs["mass_ratio"]) / 2.0}
    return {name: values[name] for name in ctx.outputs}
