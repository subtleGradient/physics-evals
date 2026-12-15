"""Milne universe (empty, coasting): background expansion only.

Empty (Omega_m = 0) and therefore open (Omega_k = 1): E(z) = 1 + z.
Distances, distance moduli, BAO ratios and H(z) follow from E(z) and Omega_k
through the harness adapters (FLRW metric, photon number conserved).  The model
predicts neither H0 nor the BAO ruler; both are declared free parameters.
Exact within its assumptions; nothing is approximated.
"""
import numpy as np


def register(T):

    @T.capability("cosmology.expansion_rate")
    def expansion_rate(ctx, z):
        return {"E": 1.0 + np.asarray(z, dtype=float)}

    @T.capability("cosmology.curvature")
    def curvature(ctx):
        return {"Omega_k": 1.0}

    @T.capability("cosmology.hubble_constant")
    def hubble_constant(ctx):
        return {"H0": ctx.params["cosmo_H0"]}

    @T.capability("cosmology.bao_ruler")
    def bao_ruler(ctx):
        return {"H0_rd_over_c": ctx.params["cosmo_H0_rd_over_c"]}
