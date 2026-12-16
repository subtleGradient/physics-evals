"""Quantised inertia (McCulloch): m_i = m (1 - 2 c^2 / (|a| Theta)), gravity Newtonian.

Galaxies (arXiv:1709.04918, Eqs. 3-8).  Newton's laws with this inertial mass, and the assumption that at a
galaxy's edge a residual acceleration 2 c^2 / Theta is always present, give

    a_pred^2 = a_bar^2 + a_bar 2 c^2 / Theta,      a_pred = a_bar sqrt(1 + 2 c^2 / (a_bar Theta)).

One body around a point mass (Eq. 4 of the same paper, as printed):

    (1 - 2 c^2 / (|a| Theta)) a = G M / r^2      =>      a = G M / r^2 + 2 c^2 / Theta,

a constant addition to the Newtonian acceleration, independent of the distance and of the mass.

Two stars of mass M each, a distance d apart (arXiv:1908.01434, Eqs. 10-13): with the same inertia,

    v_rel^2 = G M / d + sqrt((G M / d)^2 + 8 G M c^2 / Theta),

against the Newtonian 2 G M / d.  The ratio is [1 + sqrt(1 + 4 (2 c^2 / Theta) / g_N)] / 2 with g_N = G M / d^2.
The paper has no external-field effect: the field of the Galaxy does not enter.  It takes M = 1e30 kg.

Theta, the co-moving diameter of the observable universe, and that stellar mass are the declared
parameters; c, G and the astronomical unit are measured constants.  Nothing is fitted.
"""
import math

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


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    separation = inputs["separation_max_kau"] * 1.0e3 * ctx.constants["au"]
    newtonian = ctx.constants["G"] * ctx.parameters["star_mass_kg"] / separation ** 2
    return {"gravity_boost": 0.5 * (1.0 + math.sqrt(1.0 + 4.0 * minimum_acceleration(ctx) / newtonian))}
