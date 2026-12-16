"""Adapter: Newton's collision trials put to MuJoCo.

Two spheres of unit mass sliding on a line without gravity, started with the given motions, stepped at the
engine's default 0.002 s for one second.  MuJoCo has no coefficient of restitution: its contacts are soft,
a spring and a damper set by 'solref' (time constant, damping ratio).  The time constant is left at the
default 0.02 s and the searched setting is the damping ratio, between 2 (dead) and 0.05 (lively).
"""
import mujoco
from pe_theory import Abstain, observable

RADIUS = 0.5            # size of each ball, in the engine's length unit
LEAD_TIME = 0.5         # time from the start to first contact, in the engine's time unit; the run lasts twice as long
TOLERANCE = 0.005       # how far outside the engine's reach A's given motion may be, as a share of the closing speed
BISECTIONS = 40
MODEL = """<mujoco><option gravity="0 0 0"/>
  <default><geom solref="0.02 {damping_ratio}" friction="0 0 0" condim="1"/></default>
  <worldbody>
    <body pos="0 0 0"><joint type="slide" axis="1 0 0"/><geom type="sphere" size="{radius}" mass="1"/></body>
    <body pos="{gap} 0 0"><joint type="slide" axis="1 0 0"/><geom type="sphere" size="{radius}" mass="1"/></body>
  </worldbody></mujoco>"""


def _collide(motion_a, motion_b, damping_ratio):
    gap = 2.0 * RADIUS + (motion_a - motion_b) * LEAD_TIME
    model = mujoco.MjModel.from_xml_string(MODEL.format(damping_ratio=damping_ratio, radius=RADIUS, gap=gap))
    data = mujoco.MjData(model)
    data.qvel[:] = [motion_a, motion_b]
    for _ in range(int(round(2.0 * LEAD_TIME / model.opt.timestep))):
        mujoco.mj_step(model, data)
    return float(data.qvel[0]), float(data.qvel[1])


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
    return _settle(inputs, _collide, 2.0, 0.05)
