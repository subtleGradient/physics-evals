"""A static Euclidean universe with distance proportional to redshift at all redshifts.

Source on this machine: Lerner, Falomo and Scarpa 2014 (arXiv:1405.0275), Sect. 2, p.3.  Three statements,
all printed there:

  [H1] space is Euclidean and does not expand; "the redshift is due to some physical process other than expansion";
  [H2] "the relationship d = c z / H0, well-assessed in the local Universe, holds for all z";
  [H3] "F = L / [4 pi d^2 (1 + z)], where the factor (1 + z) takes into account energy losses due to the redshift";
       an object of size R at distance d subtends r = R / d.

The authors say of [H2]: "we are not here proposing any physical model that would produce such a relation" (p.3).
It differs from the tired-light law of theories/tired-light, d = (c/H0) ln(1 + z), which they call "the
Einstein-de Sitter static Universe" and set aside (p.3).

In units of c/H0:

  transverse distance (angle of a ruler)       z                    [H2, H3]
  radial distance per unit redshift            dd/dz = 1            [H2]
  luminosity distance                          z sqrt(1 + z)        [H3]   (caption of Fig. 1, p.12: m - M = 25 + 5 log(cz/H0) + 2.5 log(1 + z))

The factor sqrt(1 + z) belongs to the light as received and takes the heliocentric redshift.  The
hypotheses give no expansion rate, no temperature history and no early universe; those questions are declined.
"""
import numpy as np
from pe_cosmology import Distances, register
from pe_theory import Abstain, observable


def laws(ctx):
    return Distances(dm=lambda z: z, dh=lambda z: np.ones_like(z),
                     dl=lambda z_cmb, z_hel: z_cmb * np.sqrt(1 + z_hel),
                     unit_mpc=ctx.constants["c"] / 1000 / ctx.parameters["H0_km_s_mpc"])


register(laws, observables=("cosmo.distance_modulus", "cosmo.bao", "cosmo.distance_modulus_absolute"))

NO_MODEL = ("the source adopts d = cz/H0 as a hypothesis and proposes 'no physical model that would produce such a relation' "
            "(Lerner, Falomo & Scarpa 2014, p.3); ")


@observable("cosmo.hubble_rate")
def hubble_rate(inputs, ctx):
    raise Abstain("out of scope: " + NO_MODEL + "space does not expand, and the source does not say how fast distant galaxies age")


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    raise Abstain("out of scope: " + NO_MODEL + "it says nothing about the microwave background")


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    raise Abstain("out of scope: " + NO_MODEL + "it has no early universe and no sound horizon")


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    raise Abstain("out of scope: " + NO_MODEL + "it has no early universe and no sound horizon")


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("out of scope: " + NO_MODEL + "it has no primordial spectrum")
