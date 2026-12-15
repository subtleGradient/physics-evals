"""Flat wCDM background cosmology: flat LambdaCDM with a constant dark-energy equation of state w.

    E(z)^2 = Omega_r (1+z)^4 + Omega_m (1+z)^3 + (1 - Omega_m - Omega_r) (1+z)^(3 (1 + w)).

Everything else is as in the standard theory (theories/standard/cap_cosmology.py), whose
docstring describes the approximations: radiation from T_cmb and N_eff massless neutrinos;
the BAO ruler r_d from the DESI 2024 VI (arXiv:2404.03002) Eq. (2.5) fit with the BBN baryon
density; the CMB acoustic scale by direct integration up to a fixed decoupling redshift.
Dark energy is negligible before decoupling for the w allowed here, so the early-universe
parts apply unchanged.  Accuracy as for the standard theory: about 1e-3 in E(z) and
distances for z < 3, 0.1% in r_d and in theta_*.
"""
import math

import numpy as np


def _densities(ctx):
    """Present densities: matter and radiation in units of critical, and R_0 = 3 rho_b / (4 rho_gamma)."""
    c, G, k_B, hbar = ctx.const["c"], ctx.const["G"], ctx.const["k_B"], ctx.const["hbar"]
    rho_crit = 3.0 * ctx.params["cosmo_H0"] ** 2 / (8.0 * math.pi * G)
    # black-body photons: mass density pi^2 (k T)^4 / (15 hbar^3 c^5)
    rho_gamma = math.pi ** 2 * (k_B * ctx.params["cosmo_T_cmb"]) ** 4 / (15.0 * hbar ** 3 * c ** 5)
    # massless neutrinos: 7/8 (4/11)^(4/3) of the photon density per species
    rho_r = rho_gamma * (1.0 + 7.0 / 8.0 * (4.0 / 11.0) ** (4.0 / 3.0) * ctx.params["cosmo_N_eff"])
    # baryons: omega_b = Omega_b h^2 with h = H0/H100, so rho_b = omega_b 3 H100^2 / (8 pi G)
    rho_b = ctx.params["cosmo_omega_b"] * 3.0 * ctx.params["cosmo_H100"] ** 2 / (8.0 * math.pi * G)
    return ctx.params["cosmo_Omega_m"], rho_r / rho_crit, 3.0 * rho_b / (4.0 * rho_gamma)


def _simpson(y, x):
    """Simpson's rule on a uniform grid with an odd number of points."""
    return (x[-1] - x[0]) / (len(x) - 1) / 3.0 * (y[0] + y[-1] + 4.0 * y[1:-1:2].sum() + 2.0 * y[2:-1:2].sum())


def register(T):

    @T.capability("cosmology.expansion_rate")
    def expansion_rate(ctx, z):
        omega_m, omega_r, _ = _densities(ctx)
        a = 1.0 + np.asarray(z, dtype=float)
        dark = (1.0 - omega_m - omega_r) * a ** (3.0 * (1.0 + ctx.params["cosmo_w"]))
        return {"E": np.sqrt(omega_r * a ** 4 + omega_m * a ** 3 + dark)}

    @T.capability("cosmology.curvature")
    def curvature(ctx):
        return {"Omega_k": 0.0}

    @T.capability("cosmology.hubble_constant")
    def hubble_constant(ctx):
        return {"H0": ctx.params["cosmo_H0"]}

    @T.capability("cosmology.sound_horizon")
    def sound_horizon(ctx):
        # DESI 2024 VI (arXiv:2404.03002) Eq. (2.5):
        #   r_d = 147.05 Mpc (w_m/0.1432)^-0.23 (N_eff/3.04)^-0.1 (w_b/0.02236)^-0.13,
        # with w_x = Omega_x h^2 and h = H0 / (100 km/s/Mpc).
        h = ctx.params["cosmo_H0"] / ctx.params["cosmo_H100"]
        w_m = ctx.params["cosmo_Omega_m"] * h * h
        w_b = ctx.params["cosmo_omega_b"]
        return {"r_d": ctx.params["cosmo_rd_fid"] * (w_m / 0.1432) ** -0.23
                * (ctx.params["cosmo_N_eff"] / 3.04) ** -0.1 * (w_b / 0.02236) ** -0.13}

    @T.capability("cosmology.cmb_acoustic_scale")
    def cmb_acoustic_scale(ctx):
        omega_m, omega_r, baryon_loading = _densities(ctx)
        omega_de = 1.0 - omega_m - omega_r
        w = ctx.params["cosmo_w"]
        a_star = 1.0 / (1.0 + ctx.params["cosmo_z_star"])
        # Sound horizon, in units of c/H0:  r_* = int_0^a* da / (a^2 E sqrt(3 (1 + R_0 a))),
        # with a^2 E = sqrt(Omega_r + Omega_m a + Omega_de a^(1 - 3w)), finite at a = 0.
        a = np.linspace(0.0, a_star, 2049)
        a2E = np.sqrt(omega_r + omega_m * a + omega_de * a ** (1.0 - 3.0 * w))
        r_star = _simpson(1.0 / (a2E * np.sqrt(3.0 * (1.0 + baryon_loading * a))), a)
        # Comoving distance to decoupling (flat space), in units of c/H0:  int_0^z* dz/E, in u = ln(1+z).
        u = np.linspace(0.0, -math.log(a_star), 2049)
        E = np.sqrt(omega_r * np.exp(4.0 * u) + omega_m * np.exp(3.0 * u) + omega_de * np.exp(3.0 * (1.0 + w) * u))
        d_m = _simpson(np.exp(u) / E, u)
        return {"theta_star": r_star / d_m}
