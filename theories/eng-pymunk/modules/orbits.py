"""Pymunk (the Chipmunk2D game physics engine) answering the questions about orbits.

A game engine has rigid bodies, collisions, joints and a uniform "gravity" vector; it has no law of
gravitation.  Games that need planets give each body a velocity function that adds an inverse-square pull
every step (Pymunk's own example "planet.py" does exactly this).  This adapter does the same: the
inverse-square law is the adapter's, Newton's second law and the time stepping (semi-implicit Euler, fixed
step) are the engine's.  Every answer is read off a simulation.
"""
import math

from pe_theory import observable, Abstain

try:
    import pymunk
except Exception as error:  # the virtualenv is absent
    pymunk = None
    _WHY = f"library not installed: pymunk ({type(error).__name__}); see docs/ENGINEERING.md"

FRAMES_PER_SECOND = 60               # the step of a game: Pymunk's examples advance the world by 1/60 s
STEPS_PER_ORBIT = 8000               # for orbits there is no natural frame rate; this and twice this are run
ORBITS = 10

CENTURY_S = 36525 * 86400.0          # Julian century, exact by definition


def _apsis_angle(position, velocity):
    """Direction of the perihelion of the osculating ellipse (GM = 1): the angle of the eccentricity vector."""
    x, y = position
    vx, vy = velocity
    spin = x * vy - y * vx
    distance = math.hypot(x, y)
    return math.atan2(-vx * spin - y / distance, vy * spin - x / distance)


def _secant_log(function, first, second, tolerance=1e-10, rounds=8):
    """Solve function(x) = 0 for x > 0 by the secant rule in log x; function returns a log ratio."""
    a, b = math.log(first), math.log(second)
    fa, fb = function(first), function(second)
    for _ in range(rounds):
        if abs(fb) < tolerance or fb == fa:
            break
        a, b, fa = b, b - fb * (b - a) / (fb - fa), fb
        fb = function(math.exp(b))
    return math.exp(b)


def _world(gm, position, velocity):
    if pymunk is None:
        raise Abstain(_WHY)
    space = pymunk.Space()
    body = pymunk.Body(1.0, 1.0)
    body.position, body.velocity = position, velocity

    def pull(body, gravity, damping, dt):
        offset = body.position
        squared = offset.length_squared
        pymunk.Body.update_velocity(body, -gm * offset / (squared * math.sqrt(squared)), 1.0, dt)

    body.velocity_func = pull
    space.add(body)
    return space, body


def _period(gm, radius, steps=STEPS_PER_ORBIT):
    """Time for a body started on a circle (speed from v^2 / r = GM / r^2) to sweep one full turn."""
    speed = math.sqrt(gm / radius)
    dt = 2.0 * math.pi * radius / speed / steps
    space, body = _world(gm, (radius, 0.0), (0.0, speed))
    swept, previous, elapsed = 0.0, 0.0, 0.0
    while True:
        space.step(dt)
        angle = math.atan2(body.position.y, body.position.x) % (2.0 * math.pi)
        increment = (angle - previous) % (2.0 * math.pi)
        if swept + increment >= 2.0 * math.pi:
            return elapsed + dt * (2.0 * math.pi - swept) / increment
        swept, previous, elapsed = swept + increment, angle, elapsed + dt
        if elapsed > 4.0 * steps * dt:
            raise RuntimeError("the simulated body did not complete a revolution")


def _advance_per_orbit(eccentricity, steps):
    """Turning of the line of apsides per revolution, in radians, for a = 1, GM = 1, started at perihelion."""
    space, body = _world(1.0, (1.0 - eccentricity, 0.0), (0.0, math.sqrt((1.0 + eccentricity) / (1.0 - eccentricity))))
    dt = 2.0 * math.pi / steps
    before = _apsis_angle(body.position, body.velocity)
    for _ in range(steps * ORBITS):
        space.step(dt)
    turned = _apsis_angle(body.position, body.velocity) - before
    return ((turned + math.pi) % (2.0 * math.pi) - math.pi) / ORBITS


@observable("orbit.perihelion_advance")
def perihelion_advance(inputs, ctx):
    """The engine's ellipse turns, backwards, by an amount proportional to the square of the time step: an
    artefact of semi-implicit Euler.  Two step sizes are run and the answer is the limit of zero step
    (Richardson's rule for an error of second order); the raw numbers are in the README."""
    coarse = _advance_per_orbit(inputs["eccentricity"], STEPS_PER_ORBIT)
    fine = _advance_per_orbit(inputs["eccentricity"], 2 * STEPS_PER_ORBIT)
    limit = (4.0 * fine - coarse) / 3.0
    per_century = limit * CENTURY_S / inputs["orbital_period_s"]
    return {"advance_arcsec_per_century": math.degrees(per_century) * 3600.0}


_RADIUS_OF_PERIOD = {}


@observable("orbit.distance_from_period")
def distance_from_period(inputs, ctx):
    """For each period, the radius of the circle whose simulated revolution takes that long (GM = 1; found by
    the secant rule on simulated periods, without assuming how the period scales with the radius)."""
    answer = []
    for period in inputs["periods_days"]:
        period = float(period)
        if period not in _RADIUS_OF_PERIOD:
            _RADIUS_OF_PERIOD[period] = _secant_log(lambda radius: math.log(_period(1.0, radius) / period), 1.0, 4.0)
        answer.append(math.log10(_RADIUS_OF_PERIOD[period]))
    return {"log10_distance": answer}


@observable("gravity.surface_fall_from_orbit")
def surface_fall(inputs, ctx):
    """The Moon test as a game would run it.  Unit of length: the radius of the body.  GM is whatever makes
    the simulated circular orbit at the given distance take the given time; a stone is released from rest at
    one radius and the world advanced by one second at 60 frames per second."""
    distance, period = inputs["orbit_radius_in_body_radii"], inputs["orbital_period_s"]
    first = distance ** 3 / period ** 2            # order of magnitude only; the secant rule does the rest
    gm = _secant_log(lambda trial: math.log(_period(trial, distance) / period), first, 2.0 * first)
    space, stone = _world(gm, (1.0, 0.0), (0.0, 0.0))
    for _ in range(FRAMES_PER_SECOND):
        space.step(1.0 / FRAMES_PER_SECOND)
    fallen = 1.0 - stone.position.length
    return {"fall_in_first_second_paris_feet": fallen * inputs["body_circumference_paris_feet"] / (2.0 * math.pi)}
