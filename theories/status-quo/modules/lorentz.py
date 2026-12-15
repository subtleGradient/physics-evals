"""Special and general relativity on the null tests of the Lorentz pack.

Every answer is exact in the theory.  The two anisotropies are computed for a world with one
more number than ours, r = (limiting speed of matter)/(speed of light), reckoned in the frame
where light is isotropic; relativity is the statement r = 1, and the data say so to 1e-11.
"""
import math

from pe_theory import observable


def beta_squared(inputs, ctx):
    metres_per_km = 1000.0
    return (inputs["lab_speed_kms"] * metres_per_km / ctx.constants["c"]) ** 2


def one_minus_q_squared(b2, ratio):
    """q^2 = (1 - b^2)/(1 - b^2/r^2) is the squared ratio of the two-way speed of light along
    the motion to that across it, and the squared anisotropy of the Coulomb field of a charge
    at rest in the laboratory.  Returned as 1 - q^2, which is the small quantity."""
    return b2 * (1.0 - 1.0 / ratio ** 2) / (1.0 - b2 / ratio ** 2)


@observable("lorentz.light_speed_anisotropy")
def light_speed_anisotropy(inputs, ctx):
    """Round trips of light, speed c in the rest frame S, along and across a rod of rest length L
    moving at v = b c.  Matter is invariant under its own Lorentz group with limiting speed r c, so
    the rod along the motion has length L sqrt(1 - b^2/r^2) in S and co-moving clocks run slow by
    the same factor.  In S the round trips take
        T_par = 2 L sqrt(1 - b^2/r^2) / (c (1 - b^2)),     T_perp = 2 L / (c sqrt(1 - b^2)),
    so the two-way speeds read off the rod and the clock are c q^2 along and c q across the
    motion, and the answer is q - q^2 = q (1 - q).  For r = 1, q = 1: nothing to see.  A
    dielectric at rest in the laboratory changes neither statement ("cavity" is not used)."""
    small = one_minus_q_squared(beta_squared(inputs, ctx), inputs["matter_to_light_speed_ratio"])
    q = math.sqrt(1.0 - small)
    value = q * small / (1.0 + q)
    return {name: value for name in ctx.outputs}


@observable("lorentz.electron_kinetic_anisotropy")
def electron_kinetic_anisotropy(inputs, ctx):
    """In laboratory coordinates obtained with the electron's own Lorentz group the kinetic
    energy is isotropic and the static potential of a point charge is 1/sqrt(x^2/q^2 + y^2 + z^2)
    (Maxwell's equations with the light speed of S, boosted).  Stretching the axis along the
    motion by q makes the potential isotropic and the kinetic energy p_par^2/q^2 + p_perp^2:
    the answer is 1/q^2 - 1."""
    small = one_minus_q_squared(beta_squared(inputs, ctx), inputs["matter_to_light_speed_ratio"])
    value = small / (1.0 - small)
    return {name: value for name in ctx.outputs}


@observable("lorentz.doppler_two_laser_resonance")
def doppler_two_laser_resonance(inputs, ctx):
    """An ion moving at b sees a co-propagating wave at nu gamma (1 - b) and a counter-propagating
    one at nu gamma (1 + b).  The product of the two laboratory frequencies at resonance is the
    product of the rest frequencies times 1/(gamma^2 (1 - b^2)) = 1."""
    return {"antiparallel_laser_frequency_mhz":
            inputs["rest_frequency_parallel_mhz"] * inputs["rest_frequency_antiparallel_mhz"] / inputs["parallel_laser_frequency_mhz"]}


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    """A massless field in a Lorentz-invariant vacuum has omega = c k: no scale, no lag."""
    return {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": 0.0}


def binding_fraction(z, n, mass_u, constants):
    """Nuclear (and atomic) binding energy as a fraction of the body's mass."""
    unit = constants["m_u"]
    free = z * (constants["m_p"] + constants["m_e"]) + n * constants["m_n"]
    return free / (mass_u * unit) - 1.0


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    """General relativity assumes that every form of energy falls alike (one metric for all
    matter): zero.  If binding energy weighed r times what it resists acceleration, a body with
    binding fraction f would fall with acceleration g (1 - (r - 1) f)."""
    excess = inputs["binding_energy_weight_ratio"] - 1.0
    f_a = binding_fraction(inputs["z_a"], inputs["n_a"], inputs["mass_a_u"], ctx.constants)
    f_b = binding_fraction(inputs["z_b"], inputs["n_b"], inputs["mass_b_u"], ctx.constants)
    return {"eotvos_parameter": -excess * (f_a - f_b)}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    """Linearized general relativity: far from the source the metric perturbation can be made
    transverse and traceless; two tensor polarizations, for every source."""
    return {name: 0.0 for name in ctx.outputs}
