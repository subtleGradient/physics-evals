"""A steady vortex driven by a rotating central sphere (Newton's analysis, Principia, Book II, Prop. LII).

Newton takes the friction between neighbouring shells of the fluid to be proportional to their
relative velocity and to the area of contact, asks for the steady state, and finds that the
periodic times of the parts of the fluid are as the squares of their distances from the centre
("No constitution of a vortex can be permanent but this", Cor. 7).  A planet carried by the fluid
has the period of the fluid at its distance.  So T = k r^2 and r = sqrt(T / k); the constant is
not known and the eval leaves the unit free.
"""
import math

from pe_theory import Abstain, observable


@observable("orbit.distance_from_period")
def distance_from_period(inputs, ctx):
    return {"log10_distance": [math.log10(t) / 2.0 for t in inputs["periods_days"]]}


@observable("gravity.surface_fall_from_orbit")
def surface_fall(inputs, ctx):
    raise Abstain("out of scope: weight is the pressure of the Earth's vortex; the theory gives no relation between it and the Moon's period")


@observable("light.annual_aberration")
def annual_aberration(inputs, ctx):
    """Light is a pressure in the plenum, felt at once at any distance: a moving observer sees no displacement."""
    return {"aberration_arcsec": 0.0}
