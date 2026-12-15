"""A stationary ether, rigid rods, absolute time.

Everything is computed in the ether frame, where Maxwell's equations hold, for a laboratory moving
at v = b c.  Nothing in moving matter compensates: the motion shows at order b^2."""
import math

from pe_theory import Abstain, observable


def beta_squared(inputs, ctx):
    metres_per_km = 1000.0
    return (inputs["lab_speed_kms"] * metres_per_km / ctx.constants["c"]) ** 2


def two_way_anisotropy(b2):
    """[c2(perp) - c2(par)]/c for a rigid rod: round trips take 2L/(c (1 - b^2)) along the motion
    and 2L/(c sqrt(1 - b^2)) across it.  Written as s b^2/(1 + s), s = sqrt(1 - b^2)."""
    s = math.sqrt(1.0 - b2)
    return s * b2 / (1.0 + s)


def convection_anisotropy(b2):
    """Charges at rest in the laboratory attract through Heaviside's convection potential
    (1 - b^2)/sqrt(x^2 + (1 - b^2)(y^2 + z^2)), x along the motion.  In coordinates that make it
    isotropic, Newtonian kinetic energy along the motion is larger by 1/(1 - b^2)."""
    return b2 / (1.0 - b2)


def antiparallel_resonance(nu_1, nu_2, nu_p):
    """A receiver moving at b through the ether meets a co-propagating wave at nu (1 - b) and a
    counter-propagating one at nu (1 + b); its clock is not affected."""
    one_minus_b = nu_1 / nu_p
    return nu_2 / (2.0 - one_minus_b)


@observable("lorentz.light_speed_anisotropy")
def light_speed_anisotropy(inputs, ctx):
    if inputs["cavity"] != "vacuum":
        raise Abstain("light inside moving matter: Fresnel's drag coefficient fixes the first order in v/c only, the question is second order")
    value = two_way_anisotropy(beta_squared(inputs, ctx))
    return {name: value for name in ctx.outputs}


@observable("lorentz.electron_kinetic_anisotropy")
def electron_kinetic_anisotropy(inputs, ctx):
    value = convection_anisotropy(beta_squared(inputs, ctx))
    return {name: value for name in ctx.outputs}


@observable("lorentz.doppler_two_laser_resonance")
def doppler_two_laser_resonance(inputs, ctx):
    return {"antiparallel_laser_frequency_mhz": antiparallel_resonance(
        inputs["rest_frequency_parallel_mhz"], inputs["rest_frequency_antiparallel_mhz"], inputs["parallel_laser_frequency_mhz"])}


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    """Maxwell's equations in a structureless ether: one speed for all frequencies."""
    return {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": 0.0}
