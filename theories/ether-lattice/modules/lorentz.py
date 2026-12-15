"""Light as the elastic wave of a medium with spacing a.

A chain of elements with nearest-neighbour coupling has omega = (2 c / a) sin(k a / 2): phase
speed c for long waves, group speed c cos(k a / 2) = c [1 - (k a)^2 / 8 + ...].  With E = hbar
omega the speed of a photon is c [1 - (3/2) E^2 / E_s^2], E_s^2 = 12 (hbar c / a)^2, which is the
quadratic case of the parametrization the gamma-ray analyses use."""
from pe_theory import observable


def hubble_time_s(hubble_constant_km_s_mpc, constants):
    km_per_mpc = constants["pc"] * 1000.0        # 1e6 pc in m, divided by 1e3 m per km
    return km_per_mpc / hubble_constant_km_s_mpc


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    """Delay accumulated over the expansion history, in the form of arXiv:1305.3463 Eq. (3):
    tau_2 = (3 / (2 H0)) kappa_2 / E_s^2 = kappa_2 (a / hbar c)^2 / (8 H0)."""
    giga = 1.0e9
    hbar_c_gev_m = ctx.constants["hbar"] * ctx.constants["c"] / (giga * ctx.constants["eV"])
    wavenumber_per_gev = ctx.parameters["spacing_m"] / hbar_c_gev_m
    tau_2 = hubble_time_s(inputs["hubble_constant_km_s_mpc"], ctx.constants) * inputs["kappa_2"] * wavenumber_per_gev ** 2 / 8.0
    return {"lag_linear_s_per_gev": 0.0, "lag_quadratic_s_per_gev2": tau_2}
