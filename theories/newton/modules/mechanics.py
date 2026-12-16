"""The two calculations of Book III of the Principia that the mechanics pack asks for.

Third law.  A body in a circle of radius r with periodic time T has centripetal acceleration
(2 pi / T)^2 r (Book I, Prop. IV).  If the attraction toward the centre falls as 1/r^2, then
(2 pi / T)^2 r = k / r^2, so r^3 = k T^2 / (4 pi^2): the distance goes as the 2/3 power of the time.
The constant k belongs to the central body and is not known here; the eval leaves the unit free.

Moon test.  A satellite at n radii of a sphere of radius R has acceleration (2 pi / T)^2 n R toward it.
If that is the sphere's gravity, diminished as the square of the distance, gravity at the surface is
n^2 times larger, and a body falls half of it in the first second.
"""
import math

from pe_theory import observable


@observable("orbit.distance_from_period")
def distance_from_period(inputs, ctx):
    return {"log10_distance": [2.0 * math.log10(t) / 3.0 for t in inputs["periods_days"]]}


@observable("gravity.surface_fall_from_orbit")
def surface_fall(inputs, ctx):
    n = inputs["orbit_radius_in_body_radii"]
    radius = inputs["body_circumference_paris_feet"] / (2.0 * math.pi)
    omega = 2.0 * math.pi / inputs["orbital_period_s"]
    surface_gravity = omega ** 2 * n * radius * n ** 2
    return {"fall_in_first_second_paris_feet": surface_gravity / 2.0}
