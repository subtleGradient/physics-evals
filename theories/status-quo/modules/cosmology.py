"""Flat Lambda-CDM background: distances and expansion rate at z < 3.

Postulates used: general relativity on a homogeneous, isotropic, spatially flat
universe filled with pressureless matter and a cosmological constant, so that

    E(z)^2 = [H(z)/H0]^2 = Omega_m (1 + z)^3 + 1 - Omega_m.

Two numbers are fitted to data and declared: Omega_m, and H0 (needed only where
an absolute rate is asked).  The supernova absolute magnitude and the sound
horizon r_d are not computed here; the evals that use them profile one free
constant each, for every theory alike.

Truncation: radiation is left out.  It changes E^2 by the fraction
(1 + z)/(1 + z_eq), below one part in a thousand for z < 2.4 (z_eq is about
3400), which is under a twentieth of the smallest error bar in the cosmology
pack.  The module must not be used for the CMB without adding it.
"""
import numpy as np
from pe_cosmology import Background, register


def background(ctx):
    omega_m = ctx.parameters["Omega_m"]
    return Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + 1 - omega_m),
                      omega_k=0.0, h0_km_s_mpc=ctx.parameters["H0_km_s_mpc"])


register(background)
