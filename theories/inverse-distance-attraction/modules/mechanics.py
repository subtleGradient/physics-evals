"""Newton's mechanics with an attraction k / r (Principia, Book I, Prop. IV, Cor. 5).

Circular orbit: (2 pi / T)^2 r = k / r, so r = sqrt(k) T / (2 pi): the distance is proportional to
the periodic time.  Moon test: the satellite at n radii has acceleration (2 pi / T)^2 n R; at the
surface the attraction is n times larger; a body falls half of it in the first second.
"""
import math

from pe_theory import observable


@observable("orbit.distance_from_period")
def distance_from_period(inputs, ctx):
    return {"log10_distance": [math.log10(t) for t in inputs["periods_days"]]}


@observable("gravity.surface_fall_from_orbit")
def surface_fall(inputs, ctx):
    n = inputs["orbit_radius_in_body_radii"]
    radius = inputs["body_circumference_paris_feet"] / (2.0 * math.pi)
    omega = 2.0 * math.pi / inputs["orbital_period_s"]
    return {"fall_in_first_second_paris_feet": omega ** 2 * n ** 2 * radius / 2.0}
