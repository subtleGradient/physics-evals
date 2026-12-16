"""REBOUND with the REBOUNDx force 'gr' answering the question about Mercury's perihelion.

'gr' is REBOUNDx's post-Newtonian correction for systems with one dominant mass (Anderson et al. 1975, as
cited in the REBOUNDx documentation).  The adapter builds the two-body orbit in units a = 1, GM = 1, tells
the force the speed of light in those units, integrates 415 revolutions with IAS15 and reads the turning of
the line of apsides.  The speed of light is the SI definition; GM of the Sun follows from the semi-major
axis and period in the request (Kepler's third law, inside the unit conversion only).
"""
import math

from pe_theory import observable, Abstain

try:
    import rebound
    import reboundx
except Exception as error:  # the virtualenv is absent, or REBOUNDx was not built
    rebound = None
    _WHY = f"library not installed: rebound with reboundx ({type(error).__name__}); see docs/ENGINEERING.md"

LIGHT_SPEED_M_S = 299792458.0        # exact (SI definition of the metre)
CENTURY_S = 36525 * 86400.0          # Julian century, exact by definition
ORBITS = 415                          # Mercury's revolutions in a century, to the nearest whole one


@observable("orbit.perihelion_advance")
def perihelion_advance(inputs, ctx):
    if rebound is None:
        raise Abstain(_WHY)
    semi_major_axis, period = inputs["semi_major_axis_m"], inputs["orbital_period_s"]
    orbital_speed = 2.0 * math.pi * semi_major_axis / period          # the unit of velocity when a = 1 and GM = 1
    simulation = rebound.Simulation()
    simulation.G = 1.0
    simulation.integrator = "ias15"
    simulation.add(m=1.0)
    simulation.add(m=0.0, a=1.0, e=inputs["eccentricity"])
    extras = reboundx.Extras(simulation)
    force = extras.load_force("gr")
    extras.add_force(force)
    force.params["c"] = LIGHT_SPEED_M_S / orbital_speed
    before = simulation.particles[1].orbit(primary=simulation.particles[0]).pomega
    simulation.integrate(ORBITS * 2.0 * math.pi)
    turned = simulation.particles[1].orbit(primary=simulation.particles[0]).pomega - before
    turned = (turned + math.pi) % (2.0 * math.pi) - math.pi
    per_century = turned / ORBITS * CENTURY_S / period
    return {"advance_arcsec_per_century": math.degrees(per_century) * 3600.0}
