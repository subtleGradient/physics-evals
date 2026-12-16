"""An ether carried along completely by matter."""
from pe_theory import observable


@observable("light.drag_coefficient")
def drag_coefficient(inputs, ctx):
    """The ether in the water moves with the water at w; light moves at c/n through that ether.
    Galilean addition gives c/n + w in the laboratory: all of w is added, for any index and speed."""
    speeds = inputs["medium_speed_m_s"]
    count = len(speeds) if isinstance(speeds, list) else 1
    return {"drag_coefficient": [1.0] * count}
