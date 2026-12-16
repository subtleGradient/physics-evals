"""Light in matter that moves through a stationary ether: Fresnel's coefficient.

Added for evals/electromagnetism (owner: pk-classic-em); the Lorentz-pack module is untouched."""
from pe_theory import observable


@observable("light.drag_coefficient")
def drag_coefficient(inputs, ctx):
    """The ether stays at rest; the charges of the water move through it at w.  Only the part of the
    wave that is carried by the polarization of the matter moves with the matter.  The field of the
    wave in the ether is 1/n^2 of the total displacement, the polarization the remaining 1 - 1/n^2,
    so the wave gains (1 - 1/n^2) w (Fresnel 1818 from ether densities; Lorentz 1895 from
    Maxwell's equations in the ether frame with charges moving at w, to first order in w/c)."""
    speeds = inputs["medium_speed_m_s"]
    count = len(speeds) if isinstance(speeds, list) else 1
    return {"drag_coefficient": [1.0 - 1.0 / inputs["refractive_index_squared"]] * count}
