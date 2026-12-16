"""Dark energy under the de Sitter swampland conjecture: a scalar field rolling down an exponential potential.

Conjecture (Obied, Ooguri, Spodyneiko and Vafa, arXiv:1806.08362v3, Eq. 1.1, p.2): in any low-energy
theory that comes from a consistent quantum theory of gravity the scalar potential obeys

    |grad V| >= c V ,      c of order 1 in (reduced) Planck units,

so that a positive cosmological constant (grad V = 0 at V > 0) does not exist.  The paper says the
bound "lends support to quintessence models" (p.3) and gives the single-field case with a constant
slope, |dV/dphi| / V = lambda, for which w tends to -1 + lambda^2/3 (Eqs. 1.2-1.3).  The case that
saturates the bound is lambda = c:

    V(phi) = V0 exp(-lambda phi) ,      phi in units of the reduced Planck mass.

This module integrates that field in a flat Friedmann universe with matter and radiation.  With
N = ln a, x = (dphi/dN)/sqrt(6), y = sqrt(V / (3 H^2)) (standard variables; the equations are the
Klein-Gordon and Friedmann equations and nothing else):

    dx/dN     = -3 x + sqrt(3/2) lambda y^2 + (3/2) x (1 + w_eff)
    d ln y/dN = -sqrt(3/2) lambda x + (3/2) (1 + w_eff)
    w_eff     = x^2 - y^2 + Omega_r(a)/3
    E(a)^2    = [Omega_m a^-3 + Omega_r a^-4] / (1 - x^2 - y^2)

The field starts frozen by Hubble friction at 1 + z = 1000 (its share of the energy there is below
1e-8) and V0 is fixed by flatness today, x^2 + y^2 = 1 - Omega_m - Omega_r (one-dimensional root
search).  lambda = 0 is flat Lambda-CDM exactly.  Before the starting redshift the field is
neglected.

Baryons enter only through the sound speed of the photon-baryon plasma (the eval supplies
Omega_b h^2); photons are a black body at T_cmb, neutrinos massless with N_eff species.  The sound
horizon has the truncation theories/status-quo states (z_* and z_drag are inputs), about 1e-3.
Background only: the field's perturbations are not computed.
"""
import functools
import math

import numpy as np
from pe_cosmology import (Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter,
                          neutrino_to_photon_density, register)
from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

EARLY_ACCURACY = 1e-3          # fractional; see the docstring
START_LN_A = -math.log(1000.0)  # the field is frozen and negligible before this
GRID = 1400


def photon_density(ctx):
    """omega_gamma = Omega_gamma h^2 of a black body at the measured CMB temperature."""
    return blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)


def _evolve(slope, omega_m, omega_r, ln_y_start):
    root = math.sqrt(1.5)

    def radiation_share(n, x, y):
        matter, radiation = omega_m * math.exp(-3 * n), omega_r * math.exp(-4 * n)
        return (1 - x * x - y * y) * radiation / (matter + radiation)

    def rhs(n, state):
        x, y = state[0], math.exp(state[1])
        growth = 1.5 * (1 + x * x - y * y + radiation_share(n, x, y) / 3)
        return [-3 * x + root * slope * y * y + x * growth, -root * slope * x + growth]

    y_start = math.exp(ln_y_start)
    x_start = root * slope * y_start ** 2 / 5          # the slow-roll balance while y^2 grows as a^3 to a^4
    return solve_ivp(rhs, (START_LN_A, 0.0), [x_start, ln_y_start], t_eval=np.linspace(START_LN_A, 0.0, GRID),
                     rtol=1e-9, atol=1e-12, method="LSODA")


@functools.lru_cache(maxsize=256)
def field_history(slope, omega_m, omega_r):
    """(ln a grid, -ln(1 - x^2 - y^2) on it, w of the field today) with V0 set by flatness today."""
    target = 1 - omega_m - omega_r
    start_density = omega_m * math.exp(-3 * START_LN_A) + omega_r * math.exp(-4 * START_LN_A)
    guess = 0.5 * math.log(target / start_density)       # the value for a constant potential

    def miss(ln_y_start):
        solution = _evolve(slope, omega_m, omega_r, ln_y_start)
        return solution.y[0, -1] ** 2 + math.exp(2 * solution.y[1, -1]) - target

    ln_y_start = guess if slope == 0 else brentq(miss, guess - 0.2, guess + 3.0, xtol=1e-11)
    solution = _evolve(slope, omega_m, omega_r, ln_y_start)
    x, y = solution.y[0], np.exp(solution.y[1])
    return solution.t, -np.log1p(-(x * x + y * y)), (x[-1] ** 2 - y[-1] ** 2) / (x[-1] ** 2 + y[-1] ** 2)


def background(ctx):
    h0, slope, omega_m = (ctx.parameters[name] for name in ("H0_km_s_mpc", "potential_slope", "Omega_m"))
    omega_r = photon_density(ctx) * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"])) / (h0 / 100) ** 2
    grid, boost, _ = field_history(float(slope), float(omega_m), float(omega_r))

    def expansion(z):
        z = np.asarray(z, dtype=float)
        fluids = omega_r * (1 + z) ** 4 + omega_m * (1 + z) ** 3
        return np.sqrt(fluids * np.exp(np.interp(-np.log1p(z), grid, boost, left=0.0)))

    return Background(expansion, omega_k=0.0, h0_km_s_mpc=h0, c_km_s=ctx.constants["c"] / 1000)


def baryon_photon_ratio(inputs, ctx):
    """R0 = 3 rho_b / (4 rho_gamma) today, from the baryon density the eval supplies."""
    return 3 * inputs["omega_b_h2"] / (4 * photon_density(ctx))


register(background)


@observable("cosmo.cmb_acoustic_scale")
def cmb_acoustic_scale(inputs, ctx):
    outputs = answer_cmb_acoustic_scale(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))
    return outputs, {"sigma": {"theta_star_100": EARLY_ACCURACY * outputs["theta_star_100"]}}


@observable("cosmo.bao_absolute")
def bao_absolute(inputs, ctx):
    outputs = answer_bao_absolute(background(ctx), inputs, baryon_photon_ratio(inputs, ctx))
    return outputs, {"sigma": {"distance_over_rd": EARLY_ACCURACY * outputs["distance_over_rd"]}}


@observable("cosmo.cmb_temperature")
def cmb_temperature(inputs, ctx):
    """The field does not couple to light, so the black body cools as T0 (1 + z).  No parameter."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.relativistic_species")
def relativistic_species(inputs, ctx):
    """The field is frozen and below 1e-8 of the energy at last scattering: the neutrinos are all there is."""
    return {"n_eff": ctx.parameters["N_eff"]}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("out of scope: the conjecture constrains potentials, inflationary ones included, but the paper states no spectrum")
