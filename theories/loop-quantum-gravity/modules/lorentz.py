"""Lorentz pack.  Five answers are general relativity's, borrowed from the status quo.  One is this theory's own:
the LQG-inspired vacuum dispersion of light, linear in E / E_Planck (Gambini & Pullin 1999; Amelino-Camelia et al. 1998).

    E^2 = p^2 c^2 [1 - xi E / E_Planck]      ->  v_group = c [1 - xi E / E_Planck]   (high energies late for xi > 0)

Over cosmological distances the lag per unit energy is, in the form of arXiv:1305.3463 Eq. (3) with n = 1,

    tau_1 = xi kappa_1 / (H0 E_Planck),

with kappa_1 and H0 handed over by the eval.  The quadratic coefficient is zero: the effect is linear.
"""
from pe_theory import borrow, observable

borrow("status-quo", "modules/lorentz.py", only=["freefall.eotvos_parameter", "gw.polarization_content", "lorentz.doppler_two_laser_resonance",
                                                "lorentz.electron_kinetic_anisotropy", "lorentz.light_speed_anisotropy"])


def planck_energy_gev(constants):
    """sqrt(hbar c^5 / G) in GeV, from the constants alone."""
    joule = (constants["hbar"] * constants["c"] ** 5 / constants["G"]) ** 0.5
    return joule / (constants["eV"] * 1.0e9)


def hubble_time_s(hubble_constant_km_s_mpc, constants):
    return constants["pc"] * 1.0e3 / hubble_constant_km_s_mpc        # 1e6 pc in metres over 1e3 m per km


@observable("lorentz.photon_time_of_flight")
def photon_time_of_flight(inputs, ctx):
    tau_1 = ctx.parameters["xi"] * hubble_time_s(inputs["hubble_constant_km_s_mpc"], ctx.constants) * inputs["kappa_1"] / planck_energy_gev(ctx.constants)
    return {"lag_linear_s_per_gev": tau_1, "lag_quadratic_s_per_gev2": 0.0}
