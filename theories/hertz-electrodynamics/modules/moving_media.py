"""Light in a moving medium when the ether is fully carried along.

Maxwell's equations hold in the rest frame of the medium, where light has speed c/n.  Time is
absolute and velocities add, so in the laboratory light travelling with a medium of speed w has
speed c/n + w, and against it c/n - w: a dragging coefficient of one."""
from pe_theory import observable

FULL_DRAG = 1.0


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
    return {"fringe_displacement_on_reversal": [
        fringe_shift_on_reversal(length, speed, inputs["refractive_index"], FULL_DRAG, inputs["wavelength_m"], c)
        for length, speed in zip(inputs["column_length_m"], inputs["medium_speed_m_s"])]}


@observable("light.annual_aberration")
def annual_aberration(inputs, ctx):
    """The ether at the Earth's surface moves with the Earth.  In the frame of the telescope the
    ether is at rest and light from a star travels straight down the tube: the star is seen where it
    is, all year.  (Stokes tried to save aberration with an irrotational flow of the ether around the
    Earth; Hertz's equations have no such flow, and the answer here is zero.)"""
    return {"aberration_arcsec": 0.0}
