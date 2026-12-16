"""Light in a moving transparent body when the ether is at rest and only partly carried along.

Fresnel's hypothesis, in the form Michelson and Morley give it (Am. J. Sci. 31, 377, 1886): the
ether inside a body of refractive index n is denser than outside in the ratio n^2 (the speed of a
wave in an elastic medium going as the inverse square root of its density), and a moving body
carries with it only the excess over the density of free ether.  Conservation of ether at the
front face of a prism moving at w then requires the ether inside to move at w (n^2 - 1)/n^2.
Light in the body is carried with that velocity:

    u = c/n + w (1 - 1/n^2).

No dispersion term: the hypothesis does not say which n to take for light whose frequency, in the
frame of the body, is Doppler-shifted."""
import math

from pe_theory import observable


def fringe_shift_on_reversal(length_m, speed_m_s, index, coefficient, wavelength_m, c):
    """Two beams cross the same length of moving medium, one with the flow and one against.  The
    difference of their times is l/(u - k w) - l/(u + k w), u = c/n; reversing the flow reverses it.
    The pattern moves by twice the time difference times c/lambda fringes."""
    u = c / index
    time_difference = length_m / (u - coefficient * speed_m_s) - length_m / (u + coefficient * speed_m_s)
    return 2.0 * time_difference * c / wavelength_m


@observable("light.moving_medium_fringe_shift")
def moving_medium_fringe_shift(inputs, ctx):
    c = ctx.constants["c"]
    index = inputs["refractive_index"]
    coefficient = 1.0 - 1.0 / index ** 2
    return {"fringe_displacement_on_reversal": [
        fringe_shift_on_reversal(length, speed, index, coefficient, inputs["wavelength_m"], c)
        for length, speed in zip(inputs["column_length_m"], inputs["medium_speed_m_s"])]}


@observable("light.annual_aberration")
def annual_aberration(inputs, ctx):
    """The ether is at rest and the Earth moves through it (the partial dragging inside the telescope's
    glass and air leaves the apparent direction unchanged to first order, which is what the dragging
    coefficient was invented for).  Light crossing the telescope at speed c while the telescope moves
    sideways at v is seen inclined by the angle whose tangent is v/c.  For a circular orbit of radius
    c tau and period T, v/c = 2 pi tau / T."""
    ratio = 2.0 * math.pi * inputs["light_time_sun_to_earth_s"] / inputs["orbital_period_s"]
    return {"aberration_arcsec": math.degrees(math.atan(ratio)) * 3600.0}
