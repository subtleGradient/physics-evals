"""Lorentz's ether: a preferred frame that cannot be found.

Everything is computed in the ether frame for a laboratory moving at v = b c.  Matter is a set of
charges in equilibrium under forces that propagate through the ether with characteristic speed
r c.  For r = 1 (all forces in matter are electromagnetic in kind) a moving body is the same
equilibrium contracted by sqrt(1 - b^2) along the motion and all its periods are longer by
1/sqrt(1 - b^2) (Lorentz's theorem of corresponding states).  The input
matter_to_light_speed_ratio is r."""
import math

from pe_theory import observable


def beta_squared(inputs, ctx):
    metres_per_km = 1000.0
    return (inputs["lab_speed_kms"] * metres_per_km / ctx.constants["c"]) ** 2


def contraction_squared(b2, ratio):
    """Squared length of a moving rod along the motion, and squared rate of a moving clock,
    relative to rest: 1 - b^2/r^2."""
    return 1.0 - b2 / ratio ** 2


def one_minus_q_squared(b2, ratio):
    """1 - q^2 with q^2 = (1 - b^2)/(1 - b^2/r^2)."""
    return b2 * (1.0 - 1.0 / ratio ** 2) / contraction_squared(b2, ratio)


@observable("lorentz.light_speed_anisotropy")
def light_speed_anisotropy(inputs, ctx):
    """Ether-frame round trips along and across a rod of rest length L:
        T_par = 2 L sqrt(1 - b^2/r^2) / (c (1 - b^2)),     T_perp = 2 L / (c sqrt(1 - b^2)).
    The co-moving clock runs slow by sqrt(1 - b^2/r^2), so the laboratory reads two-way speeds
    c q^2 along and c q across the motion.  Answer q - q^2 = q (1 - q); zero for r = 1."""
    small = one_minus_q_squared(beta_squared(inputs, ctx), inputs["matter_to_light_speed_ratio"])
    q = math.sqrt(1.0 - small)
    value = q * small / (1.0 + q)
    return {name: value for name in ctx.outputs}


@observable("lorentz.electron_kinetic_anisotropy")
def electron_kinetic_anisotropy(inputs, ctx):
    """Describe the moving atom with the rods and clocks that moving matter itself provides
    (contracted by sqrt(1 - b^2/r^2), slowed by the same factor, synchronized by slow transport).
    By postulate 3 the electron's inertia is isotropic in those coordinates.  Maxwell's equations
    of the ether, rewritten in them, give a point charge the static potential
    1/sqrt(x^2/q^2 + y^2 + z^2), x along the motion.  Stretching x by q makes the potential
    isotropic and the kinetic energy p_par^2/q^2 + p_perp^2: the answer is 1/q^2 - 1, zero for
    r = 1 (Lorentz's theorem of corresponding states)."""
    small = one_minus_q_squared(beta_squared(inputs, ctx), inputs["matter_to_light_speed_ratio"])
    value = small / (1.0 - small)
    return {name: value for name in ctx.outputs}


@observable("lorentz.doppler_two_laser_resonance")
def doppler_two_laser_resonance(inputs, ctx):
    """The ion meets a co-propagating wave at nu (1 - b) and a counter-propagating one at
    nu (1 + b) per unit of ether time; its own clock runs slow by sqrt(1 - b^2).  The first
    resonance, nu_1 = nu_p (1 - b)/sqrt(1 - b^2) = nu_p k, gives b = (1 - k^2)/(1 + k^2); the
    second, nu_2 = nu_a (1 + b)/sqrt(1 - b^2), gives nu_a."""
    k = inputs["rest_frequency_parallel_mhz"] / inputs["parallel_laser_frequency_mhz"]
    b = (1.0 - k * k) / (1.0 + k * k)
    return {"antiparallel_laser_frequency_mhz": inputs["rest_frequency_antiparallel_mhz"] * math.sqrt(1.0 - b * b) / (1.0 + b)}


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    """Maxwell's equations in a structureless ether: one speed for all frequencies."""
    return {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": 0.0}
