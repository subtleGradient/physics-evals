"""Newton's speed of sound for air given its pressure and density (Principia, Book II, Prop. L, Scholium).

The same calculation as modules/sound.py, under the name the mechanics pack uses: the speed of the
pulses is sqrt(elastic force / density).
"""
import math

from pe_theory import Abstain, observable


@observable("gas.sound_speed")
def gas_sound_speed(inputs, ctx):
    pressure, density = inputs["pressure_pa"], inputs["density_kg_m3"]
    if pressure <= 0 or density <= 0:
        raise Abstain("pressure and density must be positive")
    return {"sound_speed_m_s": math.sqrt(pressure / density)}
