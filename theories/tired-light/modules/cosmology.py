"""Tired light in a static Euclidean universe.

Postulates.
  P1  Space is Euclidean and does not expand.
  P2  A photon loses energy in proportion to the distance it has travelled, dE/E = -(H0/c) dl,
      whatever its wavelength, and nothing else happens to it.  Hence 1 + z = exp(H0 d / c).
  P3  The universe looks the same at all times.

Consequences (distances in units of c/H0).
  distance of a source at redshift z           d = ln(1 + z)                       [P2]
  transverse distance (angle of a ruler)       d                                   [P1]
  radial distance per unit redshift            dd/dz = 1/(1 + z)                   [P2]
  luminosity distance                          d sqrt(1 + z)                       [P1, P2]
      each photon arrives with 1/(1 + z) of its energy; photons arrive at the rate at which
      they were emitted, so the flux carries one factor of (1 + z) where an expanding
      universe has two.  The factor belongs to the light as received, so it takes z_hel.
  no time dilation: distant clocks are seen to run at the local rate                 [P2]
  radiation temperature where the light left   the same as here, T(z) = T0          [P3]

The theory has no expansion rate and no hot early phase: the questions about H(z) and about
the sound horizon are left unanswered.
"""
import numpy as np
from pe_cosmology import Distances, register
from pe_theory import observable


def laws(ctx):
    return Distances(dm=np.log1p, dh=lambda z: 1 / (1 + z),
                     dl=lambda z_cmb, z_hel: np.log1p(z_cmb) * np.sqrt(1 + z_hel),
                     unit_mpc=ctx.constants["c"] / 1000 / ctx.parameters["H0_km_s_mpc"])


register(laws, observables=("cosmo.distance_modulus", "cosmo.bao", "cosmo.distance_modulus_absolute"))


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    return {"T_K": ctx.constants["T_cmb"] * np.ones_like(np.asarray(inputs["z"], dtype=float))}
