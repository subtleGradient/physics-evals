"""Adapter: Newton's collision trials put to Box2D (through its Python binding, pybox2d).

Two discs of unit mass on a line in a world without gravity, started with the given motions, stepped at
1/60 s with 8 velocity and 3 position iterations (the values of the Box2D manual) for one second.  Box2D
takes the larger of the two fixtures' restitutions; both are set to the searched value.
"""
import math

import Box2D
from pe_theory import Abstain, observable

RADIUS = 0.5            # size of each ball, in the engine's length unit
LEAD_TIME = 0.5         # time from the start to first contact, in the engine's time unit; the run lasts twice as long
TOLERANCE = 0.005       # how far outside the engine's reach A's given motion may be, as a share of the closing speed
BISECTIONS = 40
STEP = 1.0 / 60.0


def _collide(motion_a, motion_b, restitution):
    world = Box2D.b2World(gravity=(0.0, 0.0), doSleep=False)
    bodies = []
    for index, speed in enumerate((motion_a, motion_b)):
        body = world.CreateDynamicBody(position=(index * (2.0 * RADIUS + (motion_a - motion_b) * LEAD_TIME), 0.0),
                                       linearVelocity=(speed, 0.0))
        body.CreateCircleFixture(radius=RADIUS, density=1.0 / (math.pi * RADIUS ** 2), friction=0.0, restitution=restitution)
        bodies.append(body)
    for _ in range(int(round(2.0 * LEAD_TIME / STEP))):
        world.Step(STEP, 8, 3)
    return tuple(float(body.linearVelocity[0] * body.mass) for body in bodies)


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
