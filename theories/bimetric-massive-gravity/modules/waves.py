"""A massive graviton in the two places where the mass shows directly.

The mass m is a free parameter of the ghost-free action (de Rham, Gabadadze and Tolley,
arXiv:1011.1232).  It is declared in units of the Hubble rate: m c^2 = x hbar H0, with x = 1 at the
low end of the window the theory is studied in (arXiv:1401.4173, PDF p.7).  On a flat background the
helicity-2 waves obey E^2 = p^2 c^2 + m^2 c^4.
"""
from pe_theory import observable

KILOMETRE = 1.0e3
MEGAPARSEC_IN_PARSEC = 1.0e6


def mass_ev(hubble_km_s_mpc, ctx):
    rate = hubble_km_s_mpc * KILOMETRE / (MEGAPARSEC_IN_PARSEC * ctx.constants["pc"])           # 1/s
    return ctx.parameters["graviton_mass_in_hubble_units"] * ctx.constants["hbar"] * rate / ctx.constants["eV"]


@observable("gravity.graviton_mass")
def graviton_mass(inputs, ctx):
    return {"graviton_mass_ev": mass_ev(inputs["hubble_constant_km_s_mpc"], ctx)}


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Group velocity of a wave of frequency f: v/c = sqrt(1 - (m c^2 / h f)^2), so to first order
    c/v - 1 = (1/2)(m c^2 / h f)^2.  This eval supplies no Hubble constant; the declared one is used."""
    quantum_ev = ctx.constants["h"] * inputs["frequency_hz"] / ctx.constants["eV"]
    ratio = mass_ev(ctx.parameters["H0_km_s_mpc"], ctx) / quantum_ev
    return {"c_over_vgw_minus_1": 0.5 * ratio ** 2}
