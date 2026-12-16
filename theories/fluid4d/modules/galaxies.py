"""Galaxies: one statement, and the rest declined.

P4 gives one metric whose two potentials are equal, so the mass that bends light is the mass that holds
the stars, whatever it is made of.  That is answered.

Rotation curves, the radial acceleration relation, the Tully-Fisher relation and galaxy-galaxy lensing
need the distribution of the dark component of P5 around a galaxy.  That distribution is the outcome of
its nonlinear collapse, which this model does not compute.  Version 0.4 answered those questions with a
response law (P6) that multiplied the pull of the visible matter; it was removed in 0.5: a fluid that
acts through gravity alone cannot produce such a law (derivations/08), the law ignored the gravity of
the model's own dark component, and no variant that respects both passes both packs (derivations/07).
"""
import numpy as np
from pe_theory import Abstain, observable

REASON = ("needs the distribution of the dark component around a galaxy, which is the outcome of its nonlinear collapse "
          "and is not computed; the response law of version 0.4 was removed (it contradicted the model's own dark component)")


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    raise Abstain(REASON)


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    raise Abstain(REASON)


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    raise Abstain(REASON)


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    raise Abstain(REASON)
