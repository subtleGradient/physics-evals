"""Delay of electromagnetic action through air in the status quo (Maxwell's equations).

In a region without charges or currents Maxwell's equations give, for every component F of E and B,
  d^2 F / dt^2 = (1 / (epsilon_0 mu_0)) laplacian F,
a wave equation with speed c = 1 / sqrt(epsilon_0 mu_0).  The field of an oscillating current at a
distance of several wavelengths is an outgoing wave with phase omega (t - r / c): what happens at
the source is felt at distance r after r / c.  Air is taken as empty space.
"""
from pe_theory import Abstain, observable


@observable("em.propagation_delay")
def propagation_delay(inputs, ctx):
    if inputs.get("medium") != "air":
        raise Abstain("out of scope: only air, treated as empty space, is worked out here")
    return {"arrival_delay_s": inputs["distance_m"] / ctx.constants["c"]}
