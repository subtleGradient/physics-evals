"""Adapter: the evals' orbit questions put to REBOUND (N-body integrator) and REBOUNDx (its library of extra forces).

No law of motion is written here.  Each question is turned into a simulation in the N-body units the code
uses by default (G = 1): the unit of mass is the total mass of the system and the unit of length is the
semi-major axis the eval gives, so that the unit of time is whatever the code says the orbital period is,
divided into the period the eval gives.  The central mass is therefore never computed by a formula of the
adapter's.  Then the code integrates, and the answer is read from its particles and its orbital elements.
"""
import numpy as np
import rebound
import reboundx
from pe_theory import Abstain, observable

ORBITS = 2000          # length of the integration for a secular rate, in orbital periods
JULIAN_YEAR_S = 365.25 * 86400.0


def _two_bodies(eccentricity, light_speed, effect, companion_mass=0.0):
    """A two-body system of total mass 1 and semi-major axis 1 with one of REBOUNDx's post-Newtonian forces."""
    simulation = rebound.Simulation()
    simulation.integrator = "ias15"
    simulation.add(m=1.0 - companion_mass)
    simulation.add(m=companion_mass, a=1.0, e=eccentricity)
    simulation.move_to_com()
    extras = reboundx.Extras(simulation)
    force = extras.load_force(effect)
    force.params["c"] = light_speed
    extras.add_force(force)
    return simulation, extras


def _apsidal_rate(simulation):
    """Mean rate of turning of the longitude of pericentre, radians per unit of simulation time, and the code's period."""
    primary, body = simulation.particles[0], simulation.particles[1]
    period = body.orbit(primary=primary).P
    times = np.linspace(0.0, ORBITS * period, ORBITS + 1)
    angles = []
    for moment in times:
        simulation.integrate(moment)
        angles.append(body.orbit(primary=primary).pomega)
    return np.polyfit(times, np.unwrap(np.array(angles)), 1)[0], period


@observable("orbit.perihelion_advance")
def perihelion_advance(inputs, ctx):
    semi_major_axis, period_s = float(inputs["semi_major_axis_m"]), float(inputs["orbital_period_s"])
    # Speed of light in simulation units: length unit = a, time unit = period_s / (the code's period, 2 pi).
    unit_time_guess = period_s / (2.0 * np.pi)
    simulation, extras = _two_bodies(float(inputs["eccentricity"]), ctx.constants["c"] * unit_time_guess / semi_major_axis, "gr")
    rate, code_period = _apsidal_rate(simulation)
    unit_time_s = period_s / code_period
    per_century = rate / unit_time_s * 100.0 * JULIAN_YEAR_S
    return {"advance_arcsec_per_century": float(np.degrees(per_century) * 3600.0)}


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    if "periastron_advance_deg_per_yr" not in ctx.outputs:
        raise Abstain("an N-body integrator moves the two masses; it has no pulsar clock and traces no signal past the companion "
                      "(Einstein delay and Shapiro delay are not computed)")
    period_s = float(inputs["orbital_period_d"]) * 86400.0
    ratio = float(inputs["mass_ratio"])                      # m_A / m_B
    # Size of the relative orbit in light-seconds, from the eval's definitions: x_A = a_A sin(i) / c and
    # a_A = a m_B / (m_A + m_B).  In units of a the speed of light is then 1 / (that many light-seconds per unit time).
    relative_orbit_light_s = float(inputs["projected_semi_major_axis_s"]) / float(inputs["shapiro_shape"]) * (1.0 + ratio)
    unit_time_guess = period_s / (2.0 * np.pi)
    simulation, extras = _two_bodies(float(inputs["eccentricity"]), unit_time_guess / relative_orbit_light_s, "gr_full",
                                     companion_mass=1.0 / (1.0 + ratio))
    rate, code_period = _apsidal_rate(simulation)
    unit_time_s = period_s / code_period
    return {"periastron_advance_deg_per_yr": float(np.degrees(rate / unit_time_s * JULIAN_YEAR_S))}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    raise Abstain("REBOUNDx's post-Newtonian forces stop at first order (conservative); it has no radiation reaction, so the orbit does not decay")


@observable("orbit.distances_from_periods")
def distances_from_periods(inputs, ctx):
    simulation = rebound.Simulation()
    simulation.add(m=1.0)
    for period in np.atleast_1d(np.asarray(inputs["periods_days"], dtype=float)):
        simulation.add(m=0.0, P=float(period), e=0.0)
    centre = simulation.particles[0]
    # Each test body is started on the circular orbit the code assigns to that period, then followed for one
    # turn of the slowest body; the answer is its mean distance from the centre along the way.
    longest = max(particle.orbit(primary=centre).P for particle in simulation.particles[1:])
    distances = []
    for moment in np.linspace(0.0, longest, 65):
        simulation.integrate(moment)
        distances.append([np.sqrt((p.x - centre.x) ** 2 + (p.y - centre.y) ** 2 + (p.z - centre.z) ** 2) for p in simulation.particles[1:]])
    return {"distance": np.mean(np.array(distances), axis=0)}


@observable("gravity.surface_fall_from_orbit")
def surface_fall_from_orbit(inputs, ctx):
    orbit_radius = float(inputs["orbit_radius_in_body_radii"])
    simulation = rebound.Simulation()
    simulation.integrator = "ias15"
    simulation.add(m=1.0)
    simulation.add(m=0.0, a=1.0, e=0.0)                                    # the satellite, at unit distance
    surface = 1.0 / orbit_radius                                           # radius of the sphere in units of the orbit
    simulation.add(m=0.0, x=surface, y=0.0, z=0.0, vx=0.0, vy=0.0, vz=0.0)    # a body released from rest at the surface
    unit_time_s = float(inputs["orbital_period_s"]) / simulation.particles[1].orbit(primary=simulation.particles[0]).P
    simulation.integrate(1.0 / unit_time_s)                                # one second
    stone, centre = simulation.particles[2], simulation.particles[0]
    fallen = surface - np.sqrt((stone.x - centre.x) ** 2 + (stone.y - centre.y) ** 2 + (stone.z - centre.z) ** 2)
    radius_paris_feet = float(inputs["body_circumference_paris_feet"]) / (2.0 * np.pi)
    return {"fall_first_second_paris_feet": float(fallen * orbit_radius * radius_paris_feet)}
