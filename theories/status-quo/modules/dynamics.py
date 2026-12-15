"""General relativity where gravity moves: waves, radiating binaries, self-gravitating bodies, frames.

Every answer is the leading order a working relativist computes; where an answer is a truncated
expansion the size of the next term is returned as the theory's own sigma.
"""
import math

from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Linearized vacuum field equations in harmonic gauge: the d'Alembertian of the background
    metric annihilates the perturbation.  The characteristics are the null cones of the metric
    that light follows, at every frequency (no scale appears) and over any distance (both signals
    cross the same curved background)."""
    return {"c_over_vgw_minus_1": 0.0}


def hubble_rate_per_s(ctx):
    return ctx.parameters["H0_km_s_mpc"] * 1e3 / (1e6 * ctx.constants["pc"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Point mass in a universe with a cosmological constant (Schwarzschild-de Sitter): in the
    Newtonian limit  r'' = -GM/r^2 + (Lambda c^2 / 3) r,  and Lambda c^2 / 3 = Omega_Lambda H0^2
    in the flat model whose parameters this theory fits to the cosmology pack.  A push, about
    5e-24 m/s^2 at Saturn.  (The smooth dark matter of the Galaxy inside a planet's orbit is not
    part of the field of an isolated mass and is not added.)"""
    omega_lambda = 1.0 - ctx.parameters["Omega_m"]
    return {"extra_acceleration_m_s2": -omega_lambda * hubble_rate_per_s(ctx) ** 2 * inputs["orbit_radius_m"]}
