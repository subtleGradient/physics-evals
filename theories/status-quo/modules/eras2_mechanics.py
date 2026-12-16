"""The second pass over the historical sources, mechanics pack (evals/mechanics/hist-jupiter-oblateness).  Owner: pk-eras2.

The figure of a slowly rotating planet of cold hydrogen and helium.

Postulated, not derived here: deep inside a giant planet the pressure of the degenerate, pressure-ionized
fluid goes roughly as the square of the density, P = K rho^2 (a polytrope of index 1).  Everything else is
Newtonian gravity and hydrostatics, derived below.

With P = K rho^2 the enthalpy per unit mass is 2 K rho, and hydrostatic balance in the rotating frame says
2 K rho + U = const inside the planet, U = (gravitational potential) + (centrifugal potential
-(1/2) omega^2 s^2, s the distance from the axis).  Poisson's equation for the gravitational part and
laplacian(-(1/2) omega^2 s^2) = -2 omega^2 give a linear equation,

    laplacian U = k^2 (const - U) - 2 omega^2,         k^2 = 2 pi G / K.

Without rotation the solution is rho proportional to sin(k r) / (k r): the radius is R = pi / k whatever the
mass.  The centrifugal potential is -(1/3) omega^2 r^2 (1 - P2(cos theta)); its P2 part drives a P2 part of U
that solves the homogeneous equation and is regular at the centre, U2 = A j2(k r), j2 the spherical Bessel
function.  The gravitational part, U2 - (1/3) omega^2 r^2, must join an exterior field B / r^3 with
continuous value and slope at r = R; eliminating B,

    A [ j2(pi) + (pi / 3) j2'(pi) ] = (5 / 9) omega^2 R^2.

The surface (rho = 0) is a level surface of U, displaced by -U2(R) P2 / g with g = G M / R^2; equator
(P2 = -1/2) minus pole (P2 = 1) is (3/2) A j2(pi) / g, so the flattening is

    f = (3/2) A j2(pi) / (g R) = c m,      m = omega^2 R^3 / (G M),      c = (5/6) j2(pi) / [ j2(pi) + (pi/3) j2'(pi) ].

The Bessel functions are evaluated below (c comes out 15 / (2 pi^2) = 0.76; a uniform fluid would give 5/4 and a
point mass 1/2).  m is the ratio of centrifugal force to gravity at the surface; a satellite with period T at
n planetary radii gives G M / R^3 = 4 pi^2 n^3 / T^2 (third law), so m = (T / T_rot)^2 / n^3.

The result is of first order in m.  For Jupiter m is about a tenth, and the neglected terms are of relative
order m: that is the stated uncertainty.  It does not cover the postulate P = K rho^2.
"""
import math

from pe_theory import Abstain, observable


def spherical_bessel_2(x):
    return (3.0 / x ** 3 - 1.0 / x) * math.sin(x) - 3.0 * math.cos(x) / x ** 2


def spherical_bessel_1(x):
    return math.sin(x) / x ** 2 - math.cos(x) / x


def flattening_coefficient_index_one():
    """f / m to first order for P = K rho^2: (5/6) j2(pi) / [j2(pi) + (pi/3) j2'(pi)], with j2' = j1 - 3 j2 / x."""
    x = math.pi
    j2 = spherical_bessel_2(x)
    slope = spherical_bessel_1(x) - 3.0 * j2 / x
    return (5.0 / 6.0) * j2 / (j2 + (x / 3.0) * slope)


def centrifugal_over_gravity(inputs):
    rotation, period = inputs["rotation_period_s"], inputs["satellite_period_s"]
    distance = inputs["satellite_orbit_radius_in_planet_radii"]
    if min(rotation, period) <= 0 or distance <= 1:
        raise Abstain("periods must be positive and the satellite outside the planet")
    return (period / rotation) ** 2 / distance ** 3


@observable("planet.flattening_from_rotation")
def flattening_from_rotation(inputs, ctx):
    ratio = centrifugal_over_gravity(inputs)
    if ratio >= 0.5:
        raise Abstain("not a slow rotation: the first-order figure does not apply")
    flattening = flattening_coefficient_index_one() * ratio
    return {"flattening": flattening}, {"sigma": {"flattening": ratio * flattening}}
