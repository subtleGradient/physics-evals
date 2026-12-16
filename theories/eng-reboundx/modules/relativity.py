"""REBOUND with the REBOUNDx force 'gr' answering the question about Mercury's perihelion.

'gr' is REBOUNDx's post-Newtonian correction for systems with one dominant mass (Anderson et al. 1975, as
cited in the REBOUNDx documentation).  The adapter builds the two-body orbit in units a = 1, GM = 1, tells
the force the speed of light in those units, integrates 415 revolutions with IAS15 and reads the turning of
the line of apsides.  The speed of light is the SI definition; GM of the Sun follows from the semi-major
axis and period in the request (Kepler's third law, inside the unit conversion only).
"""
import math

import numpy as np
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


PULSAR_ORBITS = 10000
PULSAR_SAMPLES = 4001
DAYS_PER_YEAR = 365.25                # Julian year, by definition


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    """The double pulsar as two point masses under REBOUNDx's force 'gr_full' (the first post-Newtonian
    equations of motion for all bodies).  Units: total GM = 1, semi-major axis of the relative orbit = 1.  The
    only number the force needs is the speed of light in those units, and it follows from the timing inputs
    alone: the pulsar's projected orbit in light-seconds, the sine of the inclination and the mass ratio give
    the relative orbit in light-seconds, and the period gives the orbital speed.  10 000 orbits are
    integrated; the longitude of periastron is sampled at 4001 irregularly spaced times (so that its periodic
    wobble averages out) and a straight line is fitted.  Only the periastron advance is answered: the
    Einstein and Shapiro delays are about clocks and light, which an N-body integration does not contain."""
    if rebound is None:
        raise Abstain(_WHY)
    if list(ctx.outputs) != ["periastron_advance_deg_per_yr"]:
        raise Abstain("out of scope: delays of clocks and of light are not in an N-body integration")
    period_days, eccentricity = inputs["orbital_period_d"], inputs["eccentricity"]
    ratio = inputs["mass_ratio"]                                   # pulsar A over pulsar B
    light_speed = (period_days * 86400.0 * inputs["shapiro_shape"]
                   / (2.0 * math.pi * inputs["projected_semi_major_axis_s"] * (1.0 + ratio)))
    simulation = rebound.Simulation()
    simulation.G = 1.0
    simulation.integrator = "ias15"
    simulation.add(m=ratio / (1.0 + ratio))
    simulation.add(m=1.0 / (1.0 + ratio), a=1.0, e=eccentricity)
    simulation.move_to_com()
    extras = reboundx.Extras(simulation)
    force = extras.load_force("gr_full")
    extras.add_force(force)
    force.params["c"] = light_speed
    golden = (math.sqrt(5.0) - 1.0) / 2.0
    times, longitudes = [], []
    for index in range(PULSAR_SAMPLES + 1):
        simulation.integrate((index + golden * (index % 7) / 7.0) * PULSAR_ORBITS * 2.0 * math.pi / PULSAR_SAMPLES)
        times.append(simulation.t)
        longitudes.append(simulation.particles[1].orbit(primary=simulation.particles[0]).pomega)
    rate = np.polyfit(np.array(times), np.unwrap(np.array(longitudes)), 1)[0]          # radians per unit of time; one orbit is 2 pi
    return {"periastron_advance_deg_per_yr": math.degrees(rate * 2.0 * math.pi) * DAYS_PER_YEAR / period_days}
