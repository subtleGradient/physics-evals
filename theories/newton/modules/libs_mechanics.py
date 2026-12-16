"""Impact of two bodies by the third law of motion (Principia, Laws of Motion, Corollary III).  Owner: pk-libs.  Additive.

"The quantity of motion, which is collected by taking the sum of the motions directed towards the same
parts, and the difference of those that are directed to contrary parts, suffers no change from the action
of bodies among themselves."  The two bodies press each other equally and for the same time, so what one
gains the other loses, whatever their masses and however elastic they are.
"""
from pe_theory import observable


@observable("collision.motion_after")
def motion_after(inputs, ctx):
    return {"motion_b_after": inputs["motion_a_before"] + inputs["motion_b_before"] - inputs["motion_a_after"]}
