"""Light in matter that moves through Lorentz's ether.

Added for evals/electromagnetism (owner: pk-classic-em); the Lorentz-pack module is untouched."""
import math

from pe_theory import observable


@observable("light.drag_coefficient")
def drag_coefficient(inputs, ctx):
    """In the frame of the water, described with Lorentz's local time and contracted lengths, light
    has the speed c/n.  Transforming back to the ether frame with the Lorentz transformation gives
    (c/n + w)/(1 + w/(n c)); the fraction of w added is (1 - 1/n^2)/(1 + w/(n c)).  The laboratory
    is taken to be at rest in the ether; its own motion changes the answer at order v/c times w/c."""
    c = ctx.constants["c"]
    n = math.sqrt(inputs["refractive_index_squared"])
    speeds = inputs["medium_speed_m_s"]
    speeds = speeds if isinstance(speeds, list) else [speeds]
    return {"drag_coefficient": [(1.0 - 1.0 / n ** 2) / (1.0 + w / (n * c)) for w in speeds]}
