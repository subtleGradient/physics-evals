"""Newton's answers to gravity/inverse-square-short-range, galaxies/wide-binaries and
dynamics/solar-system-quadrupole.

All are the law of universal gravitation itself: every particle attracts every other with a force
G m1 m2 / r^2, at every distance, and forces add.
"""
from pe_theory import Abstain, observable


@observable("gravity.inverse_square_deviation_range")
def inverse_square_deviation_range(inputs, ctx):
    """The law is the inverse square at every separation: no departure of any strength or range."""
    return {"range_m": 0.0}


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    """Forces add: the pull of the Galaxy on the pair does not change the pull of one star on the
    other.  (Its tide does change the orbit; the eval asks for the attraction.)"""
    return {"gravity_boost": 1.0}


@observable("gravity.graviton_mass")
def graviton_mass(inputs, ctx):
    raise Abstain("Newtonian gravity acts instantly at a distance: it has no gravitational waves and nothing to carry a mass")


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    """Forces add (Corollary VI of the laws of motion: bodies urged in parallel by equal accelerative
    forces move among themselves as if those forces were absent).  No distortion: zero."""
    return {"quadrupole_s2": 0.0}
