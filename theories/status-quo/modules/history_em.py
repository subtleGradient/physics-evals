"""Two classical results of Maxwell's equations asked by the electromagnetism pack.

Delay of electromagnetic action through air.

In a region without charges or currents Maxwell's equations give, for every component F of E and B,
  d^2 F / dt^2 = (1 / (epsilon_0 mu_0)) laplacian F,
a wave equation with speed c = 1 / sqrt(epsilon_0 mu_0).  The field of an oscillating current at a
distance of several wavelengths is an outgoing wave with phase omega (t - r / c): what happens at
the source is felt at distance r after r / c.  Air is taken as empty space.

Exponent of the law of electric force.  Gauss's law, div E = rho / epsilon_0, says that the flux of E
through any closed surface equals the charge inside over epsilon_0.  For a point charge at rest the
field is radial and the same in all directions, so E times the area of a sphere of radius r is
constant.  In d dimensions of space that area grows as r^(d-1); the field, and the force on a
second charge, fall as r^-(d-1).  Written as r^-(2+q), q = d - 3.
"""
from pe_theory import Abstain, observable


@observable("em.propagation_delay")
def propagation_delay(inputs, ctx):
    if inputs.get("medium") != "air":
        raise Abstain("out of scope: only air, treated as empty space, is worked out here")
    return {"arrival_delay_s": inputs["distance_m"] / ctx.constants["c"]}


@observable("em.force_law_exponent")
def force_law_exponent(inputs, ctx):
    return {"exponent_excess": inputs["space_dimensions"] - 3.0}
