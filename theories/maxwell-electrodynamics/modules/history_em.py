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

Ratio of the units.  The force between two charges at rest is q q' / (4 pi epsilon_0 r^2); the force
per length between two parallel currents is mu_0 I I' / (2 pi r).  A charge measured in the unit
defined by the first law and in the unit defined by the second (as current times time) gives two
numbers whose ratio is 1 / sqrt(epsilon_0 mu_0), a velocity.  The wave equation above has the same
1 / (epsilon_0 mu_0): the waves travel at the ratio of the units.  Light is such a wave.

Aberration.  A ray that travels along -y in the Sun's frame has, in the frame of an observer moving
along x with speed v = beta c, the velocity components (-v, -c / gamma) (Lorentz transformation of a
velocity; its magnitude is still c).  The telescope must be tilted forward by the angle whose sine
is beta.  On a circular orbit of radius a = c tau (tau the light-time from the centre) and period T,
beta = 2 pi a / (c T) = 2 pi tau / T: the speed of light cancels.
"""
import math

from pe_theory import Abstain, observable


@observable("em.propagation_delay")
def propagation_delay(inputs, ctx):
    if inputs.get("medium") != "air":
        raise Abstain("out of scope: only air, treated as empty space, is worked out here")
    return {"arrival_delay_s": inputs["distance_m"] / ctx.constants["c"]}


@observable("em.force_law_exponent")
def force_law_exponent(inputs, ctx):
    return {"exponent_excess": inputs["space_dimensions"] - 3.0}


@observable("em.light_speed_from_units_ratio")
def light_speed_from_units_ratio(inputs, ctx):
    return {"light_speed_m_s": [float(v) for v in inputs["units_ratio_m_s"]]}


@observable("light.annual_aberration")
def annual_aberration(inputs, ctx):
    beta = 2.0 * math.pi * inputs["light_time_sun_to_earth_s"] / inputs["orbital_period_s"]
    return {"aberration_arcsec": math.degrees(math.asin(beta)) * 3600.0}
