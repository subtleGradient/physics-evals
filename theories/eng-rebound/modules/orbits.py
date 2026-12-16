"""REBOUND answering the questions about orbits by integrating them.

Every answer is read off a simulation: point masses, Newton's inverse-square attraction summed directly,
the IAS15 integrator (15th-order, adaptive, error at machine precision).  No constant of gravitation is
used: each simulation runs in units with G = 1 and the central mass fixed by the orbit given in the request.
"""
import math

from pe_theory import observable, Abstain

try:
    import rebound
except Exception as error:  # the virtualenv is absent
    rebound = None
    _WHY = f"library not installed: rebound ({type(error).__name__}); see docs/ENGINEERING.md"

CENTURY_S = 36525 * 86400.0          # Julian century, exact by definition
ORBITS = 415                          # Mercury's revolutions in a century, to the nearest whole one


def _simulation():
    if rebound is None:
        raise Abstain(_WHY)
    simulation = rebound.Simulation()
    simulation.G = 1.0
    simulation.integrator = "ias15"
    simulation.add(m=1.0)
    return simulation


@observable("orbit.perihelion_advance")
def perihelion_advance(inputs, ctx):
    """Two bodies: the Sun and a massless planet on the given ellipse, in units a = 1, GM = 1.  The orbit is
    integrated for 415 revolutions and the turning of the line of apsides is read from the final state."""
    simulation = _simulation()
    simulation.add(m=0.0, a=1.0, e=inputs["eccentricity"])
    centre, planet = simulation.particles[0], simulation.particles[1]
    before = planet.orbit(primary=centre).pomega
    simulation.integrate(ORBITS * 2.0 * math.pi)
    centre, planet = simulation.particles[0], simulation.particles[1]
    turned = planet.orbit(primary=centre).pomega - before
    turned = (turned + math.pi) % (2.0 * math.pi) - math.pi
    per_century = turned / ORBITS * CENTURY_S / inputs["orbital_period_s"]
    return {"advance_arcsec_per_century": math.degrees(per_century) * 3600.0}


@observable("orbit.distance_from_period")
def distance_from_period(inputs, ctx):
    """Massless bodies on circles round one centre with the given periods; each is integrated through one
    of its periods and must come back to where it started.  The distance is the radius of that circle."""
    periods = [float(period) for period in inputs["periods_days"]]
    answer = []
    for period in periods:
        simulation = _simulation()
        simulation.add(m=0.0, P=period, e=0.0)
        start = simulation.particles[1].xyz
        radius = simulation.particles[1].a
        simulation.integrate(period)
        end = simulation.particles[1].xyz
        if math.dist(start, end) > 1e-9 * radius:
            raise RuntimeError("the integrated orbit does not close in the given period")
        answer.append(math.log10(radius))
    return {"log10_distance": answer}


@observable("gravity.surface_fall_from_orbit")
def surface_fall(inputs, ctx):
    """The Moon test, simulated.  Unit of length: the radius of the body.  The central mass is whatever makes
    a circular orbit at the given distance take the given time; a stone is then released from rest at one
    radius and the simulation advanced by one second."""
    distance, period = inputs["orbit_radius_in_body_radii"], inputs["orbital_period_s"]
    radius_feet = inputs["body_circumference_paris_feet"] / (2.0 * math.pi)
    trial = _simulation()
    trial.add(m=0.0, a=distance, e=0.0)
    mass = (trial.particles[1].P / period) ** 2        # the period scales as 1 / sqrt(mass)
    simulation = rebound.Simulation()
    simulation.G = 1.0
    simulation.integrator = "ias15"
    simulation.add(m=mass)
    simulation.add(m=0.0, a=distance, e=0.0)
    simulation.add(m=0.0, x=1.0, y=0.0, z=0.0, vx=0.0, vy=0.0, vz=0.0)
    if abs(simulation.particles[1].P / period - 1.0) > 1e-12:
        raise RuntimeError("the simulated orbit does not have the given period")
    simulation.integrate(1.0)
    centre, stone = simulation.particles[0], simulation.particles[2]
    fallen = 1.0 - math.dist(stone.xyz, centre.xyz)
    return {"fall_in_first_second_paris_feet": fallen * radius_feet}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The acceleration REBOUND gives a body at rest at the given distance, minus the inverse-square value.
    It is zero to rounding: the code contains the inverse-square attraction of the bodies in it and nothing else."""
    radius = inputs["orbit_radius_m"]
    simulation = _simulation()                         # units: GM = 1, so the acceleration comes in units of GM / length^2
    simulation.add(m=0.0, x=1.0, y=0.0, z=0.0, vx=0.0, vy=0.0, vz=0.0)
    step = 1e-6
    simulation.integrate(step)
    sunward = -simulation.particles[1].vx / step        # mean acceleration over a step far shorter than the fall time
    extra = (sunward - 1.0) * inputs["gm_m3_s2"] / radius ** 2
    if abs(sunward - 1.0) < 1e-9:                       # below the resolution of this finite-difference reading
        extra = 0.0
    return {"extra_acceleration_m_s2": extra}


@observable("gravity.body_mean_density")
def body_mean_density(inputs, ctx):
    raise Abstain("out of scope: an N-body code takes the constant of gravitation as an input (rebound.units carries a value), and this question forbids it")
