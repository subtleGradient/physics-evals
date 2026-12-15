"""Brans-Dicke gravity in the solar system.

Only the post-Newtonian parameters are supplied (Will 2014, Table 3, scalar-tensor row with a
constant coupling): gamma = (1 + omega)/(2 + omega), beta = 1, no preferred-frame or
preferred-location effects.  Orbits, light deflection, light-time delay, gyroscope precession
and the Nordtvedt effect follow from them through the harness's PPN adapters, to first
post-Newtonian order.  The theory is a metric theory, so local physics is special-relativistic
and test bodies of any composition fall alike; those answers are given directly.
"""
import numpy as np


def register(T):

    @T.capability("gravity.ppn")
    def ppn(ctx):
        omega = ctx.params["omega_bd"]
        return {"gamma": (1.0 + omega) / (2.0 + omega), "beta": 1.0,
                "alpha1": 0.0, "alpha2": 0.0, "alpha3": 0.0, "xi": 0.0}

    @T.capability("gravity.free_fall.composition")
    def free_fall_composition(ctx, Z1, N1, m1, Z2, N2, m2):
        return {"eotvos": np.zeros(np.shape(Z1))}

    @T.capability("relativity.light_speed_anisotropy")
    def light_speed_anisotropy(ctx, v):
        return {"anisotropy": np.zeros(np.shape(v))}

    @T.capability("relativity.time_dilation")
    def time_dilation(ctx, v):
        c = ctx.const["c"]
        beta = np.asarray(v, dtype=float) / c
        return {"deficit": -np.expm1(0.5 * np.log1p(-beta * beta))}

    @T.capability("relativity.vacuum_dispersion")
    def vacuum_dispersion(ctx, E):
        return {"delay_per_length": np.zeros(np.shape(E))}
