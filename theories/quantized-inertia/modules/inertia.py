"""Quantised inertia (McCulloch): m_i = m (1 - 2 c^2 / (|a| Theta)), gravity Newtonian.

Galaxies (arXiv:1709.04918, Eqs. 3-8).  Newton's laws with this inertial mass, and the assumption that at a
galaxy's edge a residual acceleration 2 c^2 / Theta is always present, give

    a_pred^2 = a_bar^2 + a_bar 2 c^2 / Theta,      a_pred = a_bar sqrt(1 + 2 c^2 / (a_bar Theta)).

One body around a point mass (Eq. 4 of the same paper, as printed):

    (1 - 2 c^2 / (|a| Theta)) a = G M / r^2      =>      a = G M / r^2 + 2 c^2 / Theta,

a constant addition to the Newtonian acceleration, independent of the distance and of the mass.

Theta, the co-moving diameter of the observable universe, is the declared parameter; c is the measured
constant.  Nothing is fitted.
"""
import numpy as np
from pe_theory import observable


def minimum_acceleration(ctx):
    return 2.0 * ctx.constants["c"] ** 2 / ctx.parameters["Theta_m"]


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    return {"g_obs_m_s2": g_bar * np.sqrt(1.0 + minimum_acceleration(ctx) / g_bar)}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    return {"extra_acceleration_m_s2": minimum_acceleration(ctx)}
