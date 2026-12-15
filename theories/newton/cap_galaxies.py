"""Newtonian gravity of the visible matter, and nothing else.

Classical physics does make a prediction for galaxies: the centripetal
acceleration equals the Newtonian acceleration of the stars and gas that are
seen.  Its failure is the "missing mass" problem; it is kept as the yardstick.
Light is not deflected by gravity in a wave theory of light in absolute space,
so no lensing prediction is made (the corpuscular value is half of GR's and is
not part of "classical physics before 1900" as used in this suite).
"""
import numpy as np

from pe.sdk import Declined


def register(T):

    @T.capability("gravity.weak_field.acceleration_relation")
    def acceleration_relation(ctx, g_bar):
        return {"g_obs": np.asarray(g_bar, dtype=float)}

    @T.capability("gravity.weak_field.lensing_acceleration_relation")
    def lensing_acceleration_relation(ctx, g_bar):
        raise Declined("classical physics before 1900 has no agreed law for the deflection of light by gravity")

    @T.capability("galaxy.rotation_curve")
    def rotation_curve(ctx, r, g_gas, g_disk, g_bulge, M_bar):
        g = np.asarray(g_gas, dtype=float) + g_disk + g_bulge
        return {"v_circ": np.sqrt(np.maximum(r * g, 0))}

    @T.capability("galaxy.outer_circular_velocity")
    def outer_circular_velocity(ctx, M_bar, r, g_bar, z):
        return {"v": np.sqrt(np.asarray(r, dtype=float) * g_bar)}
