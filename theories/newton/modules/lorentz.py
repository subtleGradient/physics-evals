"""Newtonian mechanics with light as a wave in a medium at rest in the declared frame: absolute
time, rigid rods, Galilean addition of velocities, Maxwell's equations valid in the rest frame of
the medium.  This is what was expected before 1887."""
import math

from pe_theory import Abstain, observable


def beta_squared(inputs, ctx):
    metres_per_km = 1000.0
    return (inputs["lab_speed_kms"] * metres_per_km / ctx.constants["c"]) ** 2


@observable("lorentz.light_speed_anisotropy")
def light_speed_anisotropy(inputs, ctx):
    """Light moves at c - v and c + v along the motion and at sqrt(c^2 - v^2) across it, relative
    to a rod that does not change: two-way speeds c (1 - b^2) and c sqrt(1 - b^2).  The limiting
    speed of matter does not exist here, so the handle is not used."""
    if inputs["cavity"] != "vacuum":
        raise Abstain("light inside moving matter: Fresnel's drag coefficient fixes the first order in v/c only, the question is second order")
    b2 = beta_squared(inputs, ctx)
    s = math.sqrt(1.0 - b2)
    value = s * b2 / (1.0 + s)
    return {name: value for name in ctx.outputs}


@observable("lorentz.electron_kinetic_anisotropy")
def electron_kinetic_anisotropy(inputs, ctx):
    """Kinetic energy p^2/2m is isotropic.  The force between two charges that move together at v
    through the medium derives from Heaviside's convection potential,
    (1 - b^2)/sqrt(x^2 + (1 - b^2)(y^2 + z^2)): weaker along the motion by sqrt(1 - b^2).  In
    coordinates that make it isotropic the kinetic energy along the motion is larger by
    1/(1 - b^2)."""
    b2 = beta_squared(inputs, ctx)
    value = b2 / (1.0 - b2)
    return {name: value for name in ctx.outputs}


@observable("lorentz.doppler_two_laser_resonance")
def doppler_two_laser_resonance(inputs, ctx):
    """Absolute time: an ion moving at b through the medium meets the crests of a co-propagating
    wave at nu (1 - b) and of a counter-propagating one at nu (1 + b).  The first resonance gives
    1 - b = nu_1/nu_p, the second nu_a = nu_2/(1 + b)."""
    one_minus_b = inputs["rest_frequency_parallel_mhz"] / inputs["parallel_laser_frequency_mhz"]
    return {"antiparallel_laser_frequency_mhz": inputs["rest_frequency_antiparallel_mhz"] / (2.0 - one_minus_b)}


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    """Maxwell's equations in a structureless medium: one speed for all frequencies."""
    return {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": 0.0}


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    """Principia, Book III, Proposition VI: weight is proportional to the quantity of matter,
    taken from pendulum experiments.  An assumption of the theory."""
    return {"eotvos_parameter": 0.0}
