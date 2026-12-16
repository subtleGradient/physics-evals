"""Light as Maxwell's wave and nothing else: what it does to a free electron.

Postulates (README):
  W1  light is an electromagnetic wave; its energy is spread continuously over the wave front with density
      set by the field amplitude, at any frequency;
  W2  an electron is a point charge e of mass m that obeys Newton's law under the Lorentz force.
"""
import math

from pe_theory import observable


@observable("photon.scattered_wavelength_shift")
def scattered_wavelength_shift(inputs, ctx):
    """W1, W2 (J. J. Thomson's scattering).  The electron is driven at the frequency of the wave and radiates
    at the frequency at which it moves: the scattered wave has the wave-length of the incident one at every
    angle.  (The wave also pushes the electron forward; the Doppler shift from that drift grows with the
    exposure and the intensity and is not a fixed function of the angle.  It vanishes for a weak beam.)"""
    return {"wavelength_shift_m": 0.0}


@observable("photoelectric.stopping_potential_difference")
def stopping_potential_difference(inputs, ctx):
    """W1, W2.  A free electron in a plane wave of field amplitude E0 and angular frequency w oscillates with
    speed amplitude e E0 / (m w); the largest kinetic energy it ever has is e^2 E0^2 / (2 m w^2), and the
    irradiance is I = eps0 c E0^2 / 2, so

        K_max = e^2 I / (eps0 c m w^2).

    The stopping potential is K_max / e: proportional to the irradiance, and falling as the frequency rises.
    No threshold frequency, no term linear in frequency."""
    e, m = ctx.constants["e"], ctx.constants["m_e"]
    scale = e * inputs["irradiance_w_m2"] / (ctx.constants["epsilon_0"] * ctx.constants["c"] * m)

    def stopping(frequency_hz):
        return scale / (2.0 * math.pi * frequency_hz) ** 2

    return {"stopping_potential_difference_v": stopping(inputs["frequency_high_hz"]) - stopping(inputs["frequency_low_hz"])}
