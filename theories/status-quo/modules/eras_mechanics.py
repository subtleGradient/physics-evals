"""The newton-era evals of the mechanics pack (evals/mechanics/hist-*): Kepler's third law and the Moon test.

In the status quo these are the slow-motion, weak-field limit of general relativity; the corrections
are of order GM/(r c^2), 1e-8 for the planets, far below anything measured before 1900.
A body on a circle of radius r around a fixed centre, period T, has the centripetal acceleration
4 pi^2 r / T^2.  If the attraction of the centre falls as the inverse square of the distance,
a(r) = k / r^2, then r^3 / T^2 = k / (4 pi^2) for every body of the system: distances go as the
two-thirds power of the periods (Principia, Book I, Prop. 4, Cor. 6 for circles; Prop. 15 for
ellipses, with r the semi-major axis).  No constant of nature is needed: the scale of a system is
one unknown number, k, and the questions below either leave the scale free or supply it.
"""
import math

from pe_theory import Abstain, observable

TWO_THIRDS = 2.0 / 3.0


@observable("orbit.distances_from_periods")
def distances_from_periods(inputs, ctx):
    """Distances up to one common scale: r = T^(2/3) in units in which k / (4 pi^2) = 1."""
    periods = inputs["periods_days"]
    periods = periods if isinstance(periods, list) else [periods]
    if any(period <= 0 for period in periods):
        raise Abstain("a period must be positive")
    return {"distance": [period ** TWO_THIRDS for period in periods]}


@observable("gravity.surface_fall_from_orbit")
def surface_fall_from_orbit(inputs, ctx):
    """The Moon test.  The orbit gives the acceleration at n radii, 4 pi^2 (n R) / T^2; the inverse
    square law makes it n^2 times larger at the surface of the sphere of radius R = C / (2 pi):

        g = 4 pi^2 n^3 R / T^2 = 2 pi n^3 C / T^2,

    and a body starting from rest falls g t^2 / 2 in the time t, here one second.  The sphere
    attracts as if its mass were at its centre (Book I, Prop. 71); its rotation, the mass of the
    satellite and perturbations by a third body are not included.
    """
    radii, period, circumference = inputs["orbit_radius_in_body_radii"], inputs["orbital_period_s"], inputs["body_circumference_paris_feet"]
    if radii < 1 or period <= 0 or circumference <= 0:
        raise Abstain("the orbit must lie outside the sphere, and the period and circumference must be positive")
    acceleration = 2.0 * math.pi * radii ** 3 * circumference / period ** 2     # Paris feet per second squared
    one_second = 1.0
    return {"fall_first_second_paris_feet": 0.5 * acceleration * one_second ** 2}
