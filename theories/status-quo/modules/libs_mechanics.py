"""Questions of the mechanics pack added with the engineering codes.  Owner: pk-libs.  Additive.

collision.motion_after: two bodies that act only on each other.  Momentum is conserved (translation invariance;
in Newton's terms the third law), so the sum of the two signed motions after the impact equals the sum before,
whatever the masses and however much kinetic energy goes into heat and sound.  At pendulum speeds the
relativistic correction is of order v^2/c^2, some 1e-16, and is not applied.
"""
from pe_theory import observable


@observable("collision.motion_after")
def motion_after(inputs, ctx):
    return {"motion_b_after": inputs["motion_a_before"] + inputs["motion_b_before"] - inputs["motion_a_after"]}
