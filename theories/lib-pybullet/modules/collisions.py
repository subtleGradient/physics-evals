"""Adapter: Newton's collision trials put to Bullet (through pybullet, its Python binding).

Two spheres of unit mass on a line without gravity, started with the given motions, stepped at the engine's
default 1/240 s for one second.  Bullet multiplies the two bodies' restitutions; the searched setting is A's,
with B's at one.  One default is overridden and declared: the engine's damping of free motion (0.04, under
which a free body loses 29 per cent of its motion in a second) is set to zero, because with it the answer
would depend on how long the bodies fly before and after they meet.
"""
import pybullet
from pe_theory import Abstain, observable

RADIUS = 0.5            # size of each ball, in the engine's length unit
LEAD_TIME = 0.5         # time from the start to first contact, in the engine's time unit; the run lasts twice as long
TOLERANCE = 0.005       # how far outside the engine's reach A's given motion may be, as a share of the closing speed
BISECTIONS = 40
STEPS_PER_UNIT_TIME = 240


def _collide(motion_a, motion_b, restitution):
    client = pybullet.connect(pybullet.DIRECT)
    try:
        pybullet.setGravity(0.0, 0.0, 0.0, physicsClientId=client)
        bodies = []
        for index, speed in enumerate((motion_a, motion_b)):
            shape = pybullet.createCollisionShape(pybullet.GEOM_SPHERE, radius=RADIUS, physicsClientId=client)
            body = pybullet.createMultiBody(baseMass=1.0, baseCollisionShapeIndex=shape, physicsClientId=client,
                                            basePosition=[index * (2.0 * RADIUS + (motion_a - motion_b) * LEAD_TIME), 0.0, 0.0])
            pybullet.resetBaseVelocity(body, [speed, 0.0, 0.0], physicsClientId=client)
            pybullet.changeDynamics(body, -1, restitution=restitution if index == 0 else 1.0, lateralFriction=0.0,
                                    linearDamping=0.0, angularDamping=0.0, physicsClientId=client)
            bodies.append(body)
        for _ in range(int(round(2.0 * LEAD_TIME * STEPS_PER_UNIT_TIME))):
            pybullet.stepSimulation(physicsClientId=client)
        return tuple(float(pybullet.getBaseVelocity(body, physicsClientId=client)[0][0]) for body in bodies)
    finally:
        pybullet.disconnect(client)


def _settle(inputs, collide, softest, hardest):
    """The engine's collision of two equal bodies, with its elasticity setting adjusted until A leaves as given.

    The question gives motions, not bodies: the adapter takes two equal bodies of unit mass, so that speeds equal
    motions, and searches the engine's own elasticity setting between its two ends (bisection) for the value at
    which the simulated A has the given motion after the impact.  The answer is the simulated B's motion in that
    run.  If the engine keeps the sum of the motions, the answer does not depend on these choices."""
    a_before, b_before, a_after = (float(inputs[name]) for name in ("motion_a_before", "motion_b_before", "motion_a_after"))
    if a_before <= b_before:
        raise Abstain("the bodies do not approach each other")
    low, high = softest, hardest
    miss_low, miss_high = (collide(a_before, b_before, setting)[0] - a_after for setting in (low, high))
    if miss_low * miss_high > 0.0:
        # A's given motion is outside what two equal bodies can do in this engine: accept the nearer end if it is close.
        setting, miss = (low, miss_low) if abs(miss_low) < abs(miss_high) else (high, miss_high)
        if abs(miss) > TOLERANCE * (a_before - b_before):
            raise Abstain("no elasticity setting of this engine makes two equal bodies leave with the motion given for A; "
                          "the adapter tries no other bodies")
        return {"motion_b_after": collide(a_before, b_before, setting)[1]}
    for _ in range(BISECTIONS):
        middle = 0.5 * (low + high)
        miss = collide(a_before, b_before, middle)[0] - a_after
        if miss * miss_low > 0.0:
            low, miss_low = middle, miss
        else:
            high = middle
    return {"motion_b_after": collide(a_before, b_before, 0.5 * (low + high))[1]}


@observable("collision.motion_after")
def motion_after(inputs, ctx):
    return _settle(inputs, _collide, 0.0, 1.0)
