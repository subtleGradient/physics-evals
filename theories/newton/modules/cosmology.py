"""The Euclidean Hubble law: what absolute space and time give for cosmological distances.

Newtonian dynamics does describe a uniformly expanding cloud (v = H r), but it
has no theory of light that fixes how redshift and flux depend on that motion.
The one statement that needs none is the law as Hubble wrote it: space is
Euclidean, the distance of a galaxy is proportional to its redshift,

    d = c z / H0,

and light dims by the inverse square of that distance with no further factor.
It is declared 'postulated' for that reason.  Every cosmology reduces to it at
small z; the evals show where it stops working.

Consequences used here (distances in units of c/H0):
    luminosity distance   z
    transverse distance   z
    radial distance per unit redshift   1          (d is linear in z)
The expansion rate as a function of redshift is not defined without a theory
of light, so cosmo.hubble_rate is left unanswered.
"""
import numpy as np
from pe_cosmology import Distances, register


def hubble_law(ctx):
    return Distances(dm=lambda z: z, dh=lambda z: np.ones_like(z), dl=lambda z_cmb, z_hel: z_cmb)


register(hubble_law, observables=("cosmo.distance_modulus", "cosmo.bao"))
