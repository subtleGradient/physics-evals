"""The static Euclidean universe of Lerner, Falomo and Scarpa (arXiv:1405.0275, Sec. 2).

    distance                     d = c z / H0, at all z                       (linear Hubble relation)
    flux                         F = L / (4 pi d^2 (1 + z))                   (p.3: energy loss only)
    hence luminosity distance    d_L = d sqrt(1 + z)
    transverse distance          d                                            (Euclidean space)
    radial distance per unit z   c / H0
    time between two photons     unchanged: the flux law has no factor for a reduced arrival rate

The paper proposes no mechanism for the redshift.  Distances below are in units of c/H0.  The factor
sqrt(1 + z) belongs to the light as received and takes the heliocentric redshift.
"""
import numpy as np
from pe_cosmology import Distances, register
from pe_theory import Abstain, observable


def laws(ctx):
    return Distances(dm=lambda z: np.asarray(z, dtype=float), dh=lambda z: np.ones_like(np.asarray(z, dtype=float)),
                     dl=lambda z_cmb, z_hel: np.asarray(z_cmb, dtype=float) * np.sqrt(1 + np.asarray(z_hel, dtype=float)))


register(laws, observables=("cosmo.distance_modulus", "cosmo.bao"))


@observable("cosmo.distance_modulus_absolute")
def distance_modulus_absolute(inputs, ctx):
    raise Abstain("arXiv:1405.0275 writes d = c z / H0 and prints no value of H0")


@observable("cosmo.time_dilation")
def time_dilation(inputs, ctx):
    one = np.ones_like(np.asarray(inputs["z"], dtype=float))
    return {name: one for name in ctx.outputs}          # duration_ratio and its reciprocal aging_rate alike
