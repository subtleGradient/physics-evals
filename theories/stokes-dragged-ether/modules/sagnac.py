"""A ring of mirrors at rest on an Earth that carries its ether with it."""
from pe_theory import observable


@observable("light.sagnac_beat_frequency")
def sagnac_beat_frequency(inputs, ctx):
    """At the surface of the Earth, and more so under 1400 m of rock, the ether is at rest with
    respect to the ground: it turns with the Earth.  A ring fixed to the ground does not rotate
    with respect to the medium that carries the light, so the two senses take the same time and
    there is no beat, for any ring, latitude or rotation rate."""
    ring_rate_relative_to_ether = inputs["earth_rotation_rate_rad_s"] - inputs["earth_rotation_rate_rad_s"]
    return {"beat_frequency_hz": inputs["ring_scale_factor_hz_per_rad_s"] * ring_rate_relative_to_ether}
