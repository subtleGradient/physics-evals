"""The figure of a rotating planet as the Principia computes it (Book III, Prop. XIX).  Owner: pk-eras2.

Newton supposes the planet a fluid of uniform density.  In his canal argument the excess of the equatorial
over the polar diameter is proportional to the ratio of centrifugal force to gravity at the equator, m: for a
uniform fluid the excess is (5/4) m of the polar diameter (Newton's own arithmetic, 4/505 against 1/100,
gives 1.26 in place of 5/4).  The ratio m follows from a satellite by the third law: a satellite with period T
at n radii gives gravity at the surface 4 pi^2 n^3 R / T^2, and the centrifugal acceleration at the equator is
4 pi^2 R / T_rot^2, so m = (T / T_rot)^2 / n^3.

"These things are so upon the supposition that the body of Jupiter is uniformly dense."  That supposition is
this row's; the Principia itself remarks that Pound's measurements ask for a Jupiter denser within.
"""
from pe_theory import Abstain, observable


@observable("planet.flattening_from_rotation")
def flattening_from_rotation(inputs, ctx):
    rotation, period = inputs["rotation_period_s"], inputs["satellite_period_s"]
    distance = inputs["satellite_orbit_radius_in_planet_radii"]
    if min(rotation, period) <= 0 or distance <= 1:
        raise Abstain("periods must be positive and the satellite outside the planet")
    ratio = (period / rotation) ** 2 / distance ** 3
    excess_over_polar = 5.0 / 4.0 * ratio                   # (equatorial - polar) / polar, uniform fluid, first order
    return {"flattening": excess_over_polar / (1.0 + excess_over_polar)}
