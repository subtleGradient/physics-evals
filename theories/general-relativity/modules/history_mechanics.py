# Copied in turn 5 from theories/status-quo/modules/history_mechanics.py with only the answers this row gives (gravity.surface_fall_from_orbit, orbit.distance_from_period); the docstring is the original module's.
"""The status quo's answers to the three questions of the mechanics pack (tables of the Principia).

Orbits.  In the weak-field, slow-motion limit general relativity gives an inverse-square attraction
GM / r^2.  A circular orbit has (2 pi / T)^2 r = GM / r^2, so r = (GM T^2 / 4 pi^2)^(1/3): the
distance goes as T^(2/3).  GM of the central body is not given and the eval leaves the unit free,
so the constant is dropped.  The first relativistic correction changes r at fixed T by a fraction
of order GM / (r c^2) (1e-8 for Mercury, less for the others) and is not computed.

Moon test.  The satellite's acceleration (2 pi / T)^2 n R is the body's gravity at n radii; at the
surface gravity is n^2 times larger; a body falls half of it in the first second.

Sound.  Linearize the Euler equations about a gas at rest: the disturbance obeys a wave equation
with speed squared (dp / d rho) taken along the path the gas follows.  At audible frequencies heat
has no time to flow between compressions and rarefactions, so the path is adiabatic, p proportional
to rho^gamma, and the speed is sqrt(gamma p / rho).  For an ideal gas gamma = (f + 2) / f with f the
number of quadratic degrees of freedom that share the thermal energy: three translations and two
rotations for a molecule of two atoms.  The vibration would add two more, but its quantum is many
times kT at room temperature and it stays in its ground state.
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
    return {"fall_in_first_second_paris_feet": omega ** 2 * n ** 3 * radius / 2.0}
