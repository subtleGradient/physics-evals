"""MOND: g_obs = nu(g_bar / a0) g_bar.

What is included: the algebraic relation between the Newtonian acceleration of
the baryons and the total centripetal acceleration, with one acceleration scale
a0 and an interpolating function chosen by the variant.  What is not: the field
equation of a specific MOND theory (AQUAL, QUMOND; their disc solutions differ
from the algebraic relation by a few per cent), the external field effect, and
any relativistic completion.  Rotation curves, outer velocities and the lensing
relation are derived from this one function by the harness adapters.
"""
import numpy as np


def register(T):

    @T.capability("gravity.weak_field.acceleration_relation")
    def acceleration_relation(ctx, g_bar):
        y = np.asarray(g_bar, dtype=float) / ctx.params["a0"]
        if ctx.options["interpolation"] == "simple":
            nu = 1 / 2 + np.sqrt(1 / 4 + 1 / y)
        else:
            nu = 1 / -np.expm1(-np.sqrt(y))
        return {"g_obs": nu * g_bar}
