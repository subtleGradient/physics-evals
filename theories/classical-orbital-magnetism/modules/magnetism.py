"""Magnetism as orbiting electrons."""
from pe_theory import observable


def orbital_moment_over_angular_momentum(charge, mass):
    """A charge going round an orbit of area A in period T is a current charge/T; its moment is
    (charge/T) A.  Its angular momentum is 2 mass A / T (Kepler's area law, any closed orbit under
    a central force).  The ratio is charge/(2 mass), whatever the orbit."""
    area, period = 1.0, 1.0
    return (charge / period) * area / (2.0 * mass * area / period)


@observable("magnet.gyromagnetic_g_factor")
def gyromagnetic_g_factor(inputs, ctx):
    """g' is the ratio in units of e/(2m): one, for every material whose magnetism is electrons in orbit."""
    return {"gyromagnetic_g_factor": orbital_moment_over_angular_momentum(1.0, 1.0) / (1.0 / 2.0)}
