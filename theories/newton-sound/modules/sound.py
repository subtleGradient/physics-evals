"""Newton's speed of sound (Principia, Book II, Propositions 48-50).

A slab of fluid between x and x + dx is pushed by the difference of the elastic forces on its two
faces.  If the elastic force (pressure) is proportional to the density, p = k rho, the displacement
obeys a wave equation with speed squared dp/d rho = k = p / rho.  Nothing about heat enters: the
proportionality is Boyle's law, which holds at constant temperature.
"""
import math

from pe_theory import Abstain, observable


@observable("fluid.sound_speed")
def sound_speed(inputs, ctx):
    pressure, density = inputs["pressure_pa"], inputs["density_kg_m3"]
    if pressure <= 0 or density <= 0:
        raise Abstain("pressure and density must be positive")
    return {"sound_speed_m_s": math.sqrt(pressure / density)}
