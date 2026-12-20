# Copied in turn 5 from theories/status-quo/modules/dynamics.py with only the answers this row gives (orbit.anomalous_acceleration); the docstring is the original module's.
"""General relativity where gravity moves: waves, radiating binaries, self-gravitating bodies, frames.

Every answer is the leading order a working relativist computes; where an answer is a truncated
expansion the size of the next term is returned as the theory's own sigma.
"""

from pe_theory import observable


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
