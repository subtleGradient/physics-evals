"""Galactic kinematics as stated in Binyamin's sources (nothing added, nothing repaired).

Permalink base: https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/
  P = AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex      (Sec. 11.6, items 5-9)
  C = Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex  (box "Galactic Kinematics & Shear" and its proof)
  L = AsymmetricTensor/Applications/Geometry.lean

What the sources state:
  [1] a_0(z) = c^2 / (2 pi R_h0 (1+z))                        P#L1677, C#L250, C#L1353
  [2] H_0 = c / R_h0                                          C#L185 (z = 0)
  [3] where g = G M_bar / r^2 exceeds a_0 the rotation is Newtonian ("a free rotational state
      structured by Newtonian gravity"), v = sqrt(G M_bar / r) for a point mass
                                                              P#L1681-L1682, C#L1356-L1362
  [4] transition radius r_t = sqrt(G M_bar / a_0(z))          P#L1695, C#L252
  [5] for r_t < r < R_max the velocity is constant, v_rot^4 = a_0(z) G M_bar
                                                              P#L1712-L1715, C#L253, L#L669
  [6] the plateau ends at R_max = v_rot / H_0                 P#L1707, C#L255
  [7] lensing: deflection "proportional to" the line integral of grad n_iso + sin(I) grad n_cyl
                                                              P#L1751

R_h0 is the declared parameter at_R_h0, fixed at the sources' "R_h0 ~ 4200 Mpc" (C#L158), which gives
their a_0 ~ 1.10e-10 m/s^2 (C#L250).  Nothing is adjustable in this sector.  In the sources R_h0 is the
same length as the scale radius K of the cosmology sector (parameter cle_K, which the harness fits to
cosmological data); they are kept as two declared numbers so that galaxy data do not refit K.

Judgment calls, each the most literal reading available:
  * [3] is applied as the Newtonian acceleration of the observed baryons (the capability input), which
    for a point mass is the sources' G M_bar / r^2.
  * galaxy.rotation_curve and galaxy.outer_circular_velocity use [4] with the total baryonic mass, as
    written, so the plateau [5] starts at r_t whatever the local acceleration is there.
  * gravity.weak_field.acceleration_relation is [3] and [5] rewritten with g = G M_bar / r^2, the
    sources' own definition of g: g_obs = g for g > a_0 and v_rot^2 / r = sqrt(a_0 g) below.  It is
    exact for a point mass; for a disc it reads the sources' g as the local Newtonian acceleration.
  * Beyond R_max the sources give no formula: declined.
  * [7] fixes neither the constant of proportionality nor the extent of the 2D stress field along
    the line of sight, so no excess surface density can be computed from it: declined.
"""
import math

import numpy as np

from pe.sdk import Declined


def _a0(ctx, z=0):
    c = ctx.const["c"]
    return c * c / (2 * math.pi * ctx.params["at_R_h0"] * (1 + z))            # [1]


def _zones(ctx, r, g_bar, M_bar, z=0):
    G, c = ctx.const["G"], ctx.const["c"]
    a0 = _a0(ctx, z)
    r_t = np.sqrt(G * M_bar / a0)                                            # [4]
    v_rot = np.sqrt(np.sqrt(a0 * G * M_bar))                                 # [5]
    R_max = v_rot * ctx.params["at_R_h0"] / c                                  # [6] with [2]
    if np.any(r > R_max):
        raise Declined("the sources give no rotation law beyond R_max = v_rot / H_0")
    newtonian = np.sqrt(np.maximum(r * g_bar, 0))                            # [3]
    return np.where(r < r_t, newtonian, v_rot)


def register(T):

    @T.capability("gravity.weak_field.acceleration_relation")
    def acceleration_relation(ctx, g_bar):
        # The sources state the law in terms of a galaxy's TOTAL baryonic mass and a transition
        # radius, not as a function of the local Newtonian acceleration, and the capability asks
        # theories of that kind not to answer.  (For a point mass the zones reduce to
        # g_obs = g_bar above a_0 and sqrt(a_0 g_bar) below; an independent review judged that
        # scoring that restatement on binned data was a reading he did not make.)  His law is
        # asked in its own variables by galaxy.rotation_curve and galaxy.outer_circular_velocity.
        raise Declined("the sources state the law per galaxy (total mass, transition radius), "
                       "not as a relation between local accelerations")

    @T.capability("galaxy.rotation_curve")
    def rotation_curve(ctx, r, g_gas, g_disk, g_bulge, M_bar):
        r = np.asarray(r, dtype=float)
        return {"v_circ": _zones(ctx, r, np.asarray(g_gas, dtype=float) + g_disk + g_bulge, M_bar)}

    @T.capability("galaxy.outer_circular_velocity")
    def outer_circular_velocity(ctx, M_bar, r, g_bar, z):
        M_bar, r, z = (np.asarray(x, dtype=float) for x in (M_bar, r, z))
        return {"v": _zones(ctx, r, np.asarray(g_bar, dtype=float), M_bar, z)}

    @T.capability("gravity.weak_field.lensing_acceleration_relation")
    def lensing_acceleration_relation(ctx, g_bar):
        raise Declined("the sources give the deflection only up to a constant of proportionality [7]")
