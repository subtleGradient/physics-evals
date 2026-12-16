"""A ring of mirrors turning in the ether.

Added for evals/electromagnetism (owner: pk-classic-em); the Lorentz-pack module is untouched."""
import math

from pe_theory import observable


@observable("light.sagnac_beat_frequency")
def sagnac_beat_frequency(inputs, ctx):
    """Light moves at c in the ether; the ring turns in it at Omega_n about its normal.  The beam
    that runs with the rotation has to catch up with the mirrors, the other meets them early: the
    round trips differ by 4 A Omega_n / c^2 and the two resonant frequencies of the ring by
    4 A Omega_n / (L lambda).  The Earth's rotation is a rotation with respect to the ether
    whatever the ether's drift past the Earth is, and the drift adds nothing at first order;
    the contraction of the ring and the slowing of clocks are of second order."""
    rate_through_ring = inputs["earth_rotation_rate_rad_s"] * math.sin(inputs["latitude_rad"])
    return {"beat_frequency_hz": inputs["ring_scale_factor_hz_per_rad_s"] * rate_through_ring}
