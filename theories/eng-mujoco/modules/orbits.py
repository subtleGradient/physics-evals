"""MuJoCo (the robotics and reinforcement-learning physics engine) answering the questions about orbits.

MuJoCo simulates articulated rigid bodies with contacts; its "gravity" is one uniform vector.  There is no
law of gravitation in it.  The adapter switches the uniform gravity off and supplies an inverse-square
pull on one free body through the engine's passive-force callback (the documented hook for user forces,
evaluated at every stage of the integrator).  The inverse-square law is the adapter's; the equations of
motion and the time stepping (MuJoCo's fourth-order Runge-Kutta, fixed step) are the engine's.  Every
answer is read off a simulation.
"""
import math

from pe_theory import observable, Abstain

try:
    import mujoco
except Exception as error:  # the virtualenv is absent
    mujoco = None
    _WHY = f"library not installed: mujoco ({type(error).__name__}); see docs/ENGINEERING.md"

STEPS_PER_ORBIT = 4000
ORBITS = 10
DEFAULT_TIMESTEP_S = 0.002           # MuJoCo's default option timestep; used for the one-second fall

MODEL = """
<mujoco>
  <option gravity="0 0 0" integrator="RK4" timestep="{timestep!r}"/>
  <worldbody>
    <body pos="{x!r} {y!r} 0">
      <freejoint/>
      <geom type="sphere" size="0.001" mass="1" contype="0" conaffinity="0"/>
    </body>
  </worldbody>
</mujoco>
"""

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


class _World:
    def __init__(self, gm, position, velocity, timestep):
        if mujoco is None:
            raise Abstain(_WHY)
        self.model = mujoco.MjModel.from_xml_string(MODEL.format(timestep=timestep, x=position[0], y=position[1]))
        self.data = mujoco.MjData(self.model)
        self.data.qvel[0], self.data.qvel[1] = velocity
        self.gm = gm

    def _pull(self, model, data):
        x, y, z = data.qpos[0], data.qpos[1], data.qpos[2]
        cube = (x * x + y * y + z * z) ** 1.5
        data.qfrc_passive[0] -= self.gm * x / cube
        data.qfrc_passive[1] -= self.gm * y / cube
        data.qfrc_passive[2] -= self.gm * z / cube

    def step(self, count=1):
        mujoco.set_mjcb_passive(self._pull)
        try:
            for _ in range(count):
                mujoco.mj_step(self.model, self.data)
        finally:
            mujoco.set_mjcb_passive(None)

    @property
    def position(self):
        return float(self.data.qpos[0]), float(self.data.qpos[1])

    @property
    def velocity(self):
        return float(self.data.qvel[0]), float(self.data.qvel[1])


def _period(gm, radius, steps=STEPS_PER_ORBIT):
    """Time for a body started on a circle (speed from v^2 / r = GM / r^2) to sweep one full turn."""
    speed = math.sqrt(gm / radius)
    dt = 2.0 * math.pi * radius / speed / steps
    world = _World(gm, (radius, 0.0), (0.0, speed), dt)
    swept, previous, elapsed = 0.0, 0.0, 0.0
    while True:
        world.step()
        x, y = world.position
        angle = math.atan2(y, x) % (2.0 * math.pi)
        increment = (angle - previous) % (2.0 * math.pi)
        if swept + increment >= 2.0 * math.pi:
            return elapsed + dt * (2.0 * math.pi - swept) / increment
        swept, previous, elapsed = swept + increment, angle, elapsed + dt
        if elapsed > 4.0 * steps * dt:
            raise RuntimeError("the simulated body did not complete a revolution")


@observable("orbit.perihelion_advance")
def perihelion_advance(inputs, ctx):
    """Ten revolutions of the given ellipse (a = 1, GM = 1) at 4000 steps per revolution; the turning of the
    line of apsides is read from the final state.  With Runge-Kutta the numerical turning is below a
    thousandth of an arcsecond per century, so the number returned is the engine's answer: none."""
    eccentricity = inputs["eccentricity"]
    world = _World(1.0, (1.0 - eccentricity, 0.0), (0.0, math.sqrt((1.0 + eccentricity) / (1.0 - eccentricity))),
                   2.0 * math.pi / STEPS_PER_ORBIT)
    before = _apsis_angle(world.position, world.velocity)
    world.step(STEPS_PER_ORBIT * ORBITS)
    turned = _apsis_angle(world.position, world.velocity) - before
    per_orbit = ((turned + math.pi) % (2.0 * math.pi) - math.pi) / ORBITS
    per_century = per_orbit * CENTURY_S / inputs["orbital_period_s"]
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
            _RADIUS_OF_PERIOD[period] = _secant_log(lambda radius: math.log(_period(1.0, radius, 1000) / period), 1.0, 4.0)
        answer.append(math.log10(_RADIUS_OF_PERIOD[period]))
    return {"log10_distance": answer}


@observable("gravity.surface_fall_from_orbit")
def surface_fall(inputs, ctx):
    """The Moon test in the engine.  Unit of length: the radius of the body.  GM is whatever makes the
    simulated circular orbit at the given distance take the given time; a stone is released from rest at one
    radius and the engine advanced by one second at its default time step."""
    distance, period = inputs["orbit_radius_in_body_radii"], inputs["orbital_period_s"]
    first = distance ** 3 / period ** 2            # order of magnitude only; the secant rule does the rest
    gm = _secant_log(lambda trial: math.log(_period(trial, distance, 1000) / period), first, 2.0 * first)
    world = _World(gm, (1.0, 0.0), (0.0, 0.0), DEFAULT_TIMESTEP_S)
    world.step(round(1.0 / DEFAULT_TIMESTEP_S))
    x, y = world.position
    fallen = 1.0 - math.hypot(x, y)
    return {"fall_in_first_second_paris_feet": fallen * inputs["body_circumference_paris_feet"] / (2.0 * math.pi)}
