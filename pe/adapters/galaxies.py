"""Galaxy adapters: observables that follow from a local acceleration relation.

A theory that states only g_obs = f(g_bar) (gravity.weak_field.acceleration_relation)
is scored on rotation curves, on the baryonic Tully-Fisher relation and on the
weak-lensing acceleration relation through the three derivations below.  Each
states its assumption; a theory that rejects one answers that capability itself.
"""
from __future__ import annotations

import numpy as np

from . import adapter

TINY = 1.0e-300     # keeps g_bar positive where a central gas hole makes the baryonic pull point outwards


@adapter(provides="galaxy.rotation_curve",
         requires=["gravity.weak_field.acceleration_relation"],
         assumes="the centripetal acceleration in the disc plane is the theory's function of the local "
                 "Newtonian baryonic acceleration alone (exact for modified inertia on circular orbits; "
                 "within a few per cent of the field solution for discs in modified-Poisson theories)")
def rotation_curve(ask, const, r, g_gas, g_disk, g_bulge, M_bar):
    r = np.asarray(r, dtype=float)
    g_bar = np.asarray(g_gas, dtype=float) + np.asarray(g_disk, dtype=float) + np.asarray(g_bulge, dtype=float)
    g_obs = np.asarray(ask("gravity.weak_field.acceleration_relation", g_bar=np.maximum(g_bar, TINY))["g_obs"],
                       dtype=float)
    return {"v_circ": np.sqrt(np.maximum(r * g_obs, 0.0))}


@adapter(provides="galaxy.outer_circular_velocity",
         requires=["gravity.weak_field.acceleration_relation"],
         assumes="the centripetal acceleration is the theory's function of the local Newtonian baryonic "
                 "acceleration alone, and that function does not depend on redshift (M_bar and z are ignored)")
def outer_circular_velocity(ask, const, M_bar, r, g_bar, z):
    r, g_bar = np.asarray(r, dtype=float), np.asarray(g_bar, dtype=float)
    g_obs = np.asarray(ask("gravity.weak_field.acceleration_relation", g_bar=np.maximum(g_bar, TINY))["g_obs"],
                       dtype=float)
    return {"v": np.sqrt(np.maximum(r * g_obs, 0.0))}


@adapter(provides="gravity.weak_field.lensing_acceleration_relation",
         requires=["gravity.weak_field.acceleration_relation"],
         assumes="light is deflected by the same effective potential that binds orbiting matter, with the "
                 "general-relativistic factor of two (no gravitational slip), and the total profile is close "
                 "enough to isothermal that 4 G DeltaSigma(R) equals the centripetal acceleration at r = R")
def lensing_acceleration_relation(ask, const, g_bar):
    g_obs = ask("gravity.weak_field.acceleration_relation", g_bar=np.asarray(g_bar, dtype=float))["g_obs"]
    return {"g_lens": np.asarray(g_obs, dtype=float)}
