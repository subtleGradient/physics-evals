"""A planet carried by a fluid vortex, in the one form that gives a number.

Descartes (Principia Philosophiae, 1644) has the planets swept round the Sun by a whirlpool of subtle
matter, and gives no law for how fast the whirlpool turns at each distance.  The only quantitative
statement comes from his critic.  Newton, Principia, Book II, Proposition 52: if a solid sphere turns
uniformly in a uniform, unbounded fluid and the fluid is kept in motion by that rotation alone, with a
friction between neighbouring layers proportional to their relative velocity, then in the steady
state "the periodic times of the parts of the fluid are as the squares of their distances from the
centre of the sphere" (and Cor. 7: "No constitution of a vortex can be permanent but this").

A body floating in the vortex goes round with the fluid, so T = k r^2 and r = sqrt(T / k).
"""
from pe_theory import Abstain, observable


@observable("orbit.distances_from_periods")
def distances_from_periods(inputs, ctx):
    """Distances up to one common scale, in units in which k = 1."""
    periods = inputs["periods_days"]
    periods = periods if isinstance(periods, list) else [periods]
    if any(period <= 0 for period in periods):
        raise Abstain("a period must be positive")
    return {"distance": [period ** 0.5 for period in periods]}
