"""The de Sitter swampland conjecture as a cosmology: dark energy is a scalar field rolling down an exponential potential.

Obied, Ooguri, Spodyneiko and Vafa (arXiv:1806.08362) conjecture that in any consistent theory of quantum gravity

    |grad V| >= c V          (their Eq. 1.1),  c of order one in Planck units,

so that a positive cosmological constant (grad V = 0, V > 0) is not allowed, and the dark energy must be the
potential energy of a field that is still rolling.  The paper does not fix c.  The one value it derives for our
world is its Eq. (2.14): if the ten-dimensional supergravity description is valid, the null energy condition
holds and the internal space has zero or negative average curvature, then

    |grad V| / V >= lambda_NEC = 2 sqrt((D - d) / ((D - 2)(d - 2))) = sqrt(3/2) ~ 1.2      for d = 4, D = 10.

This row is that statement, taken at its boundary: one canonical scalar field with V = V0 exp(-lambda phi),
lambda = lambda_NEC (the gentlest potential the bound allows, hence the case closest to a cosmological constant),
in general relativity on a flat homogeneous background with matter and radiation.  The authors themselves note
that data require c below about 0.6 and call the assumptions behind 1.2 too strong (p.11 of the PDF); the row
shows what this board's data say.

Equations, with N = ln a, a prime for d/dN, phi in units of the reduced Planck mass, u = V / (3 H0^2):

    E^2 = H^2 / H0^2 = [Omega_m e^(-3N) + Omega_r e^(-4N) + u] / (1 - phi'^2 / 6)
    phi'' = -(3 + H'/H) phi' + 3 lambda u / E^2,        H'/H = -(3/2) [phi'^2 / 3 + (Omega_m e^(-3N) + (4/3) Omega_r e^(-4N)) / E^2]

The field starts frozen (phi' = 0) at redshift 1000, where the potential is 1e-9 of the matter density, and the
starting value of u is found by shooting so that E = 1 today (flatness).  Above redshift 1000 the potential is
held at its starting value.  The early universe and the sound horizon are those of theories/status-quo, with the
same routines of sdk/python/pe_cosmology.py and the same truncation (massless neutrinos, recombination history
taken as given: one part in a thousand).

Omega_m and H0 are fitted (derivations/fit_cosmology.py); lambda is not.  The fit script scans other slopes by
passing a parameter 'potential_slope' that the manifest does not declare; the harness never sends it.
"""
import math

import numpy as np
from pe_cosmology import (Background, answer_bao_absolute, answer_cmb_acoustic_scale, blackbody_density_parameter,
                          neutrino_to_photon_density, register)
from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

EARLY_ACCURACY = 1e-3          # fractional; see the docstring
START_REDSHIFT = 1000.0        # the field is frozen before this
_HISTORIES = {}


def slope_of(parameters):
    """lambda_NEC of arXiv:1806.08362 Eq. (2.14), unless the fit script's scan supplies another slope."""
    if "potential_slope" in parameters:
        return float(parameters["potential_slope"])
    total, seen = parameters["total_dimensions"], parameters["macroscopic_dimensions"]
    return 2 * math.sqrt((total - seen) / ((total - 2) * (seen - 2)))


def rolling_field(omega_m, omega_r, slope):
    """(starting potential u, dense solution [phi, phi'] in N) of the field equation, shot to E(today) = 1."""
    key = (omega_m, omega_r, slope)
    if key not in _HISTORIES:
        start = -math.log1p(START_REDSHIFT)

        def history(u_start):
            def slopes(n, state):
                field, rate = state
                matter, radiation = omega_m * math.exp(-3 * n), omega_r * math.exp(-4 * n)
                potential = u_start * math.exp(-slope * field)
                e_squared = (matter + radiation + potential) / (1 - rate * rate / 6)
                friction = 3 - 1.5 * (rate * rate / 3 + (matter + 4 / 3 * radiation) / e_squared)
                return [rate, -friction * rate + 3 * slope * potential / e_squared]
            return solve_ivp(slopes, [start, 0.0], [0.0, 0.0], rtol=1e-10, atol=1e-13, dense_output=True)

        def closure(u_start):
            field, rate = history(u_start).y[:, -1]
            return (omega_m + omega_r + u_start * math.exp(-slope * field)) / (1 - rate * rate / 6) - 1

        constant = 1 - omega_m - omega_r                    # the value for a field that never moves
        u_start = brentq(closure, 0.5 * constant, 50 * constant, xtol=1e-13) if slope else constant
        if len(_HISTORIES) > 64:
            _HISTORIES.clear()
        _HISTORIES[key] = (u_start, history(u_start).sol)
    return _HISTORIES[key]


def expansion_rate(omega_m, omega_r, slope):
    """Vectorised E(z) = H(z)/H0."""
    u_start, solution = rolling_field(omega_m, omega_r, slope)

    def rate_of(z):
        z = np.asarray(z, dtype=float)
        late = np.minimum(z, START_REDSHIFT)
        field, rate = solution(-np.log1p(late))
        potential = np.where(z < START_REDSHIFT, u_start * np.exp(-slope * field), u_start)
        kinetic = np.where(z < START_REDSHIFT, rate * rate / 6, 0.0)
        with np.errstate(over="ignore"):
            return np.sqrt((omega_m * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + potential) / (1 - kinetic))
    return rate_of


def equation_of_state_today(omega_m, omega_r, slope):
    """w = (kinetic - potential) / (kinetic + potential) of the field today; used by the fit report."""
    u_start, solution = rolling_field(omega_m, omega_r, slope)
    field, rate = solution(0.0)
    kinetic, potential = rate * rate / 6, u_start * math.exp(-slope * field)      # E = 1 today
    return (kinetic - potential) / (kinetic + potential)


def photon_density(ctx):
    """omega_gamma = Omega_gamma h^2 of a black body at the measured CMB temperature."""
    return blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)


def densities(ctx):
    omega_m, h0 = ctx.parameters["Omega_m"], ctx.parameters["H0_km_s_mpc"]
    radiation = photon_density(ctx) * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"]))
    return omega_m, radiation / (h0 / 100) ** 2, h0


def background(ctx):
    omega_m, omega_r, h0 = densities(ctx)
    return Background(expansion_rate(omega_m, omega_r, slope_of(ctx.parameters)), omega_k=0.0, h0_km_s_mpc=h0,
                      c_km_s=ctx.constants["c"] / 1000)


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
    """The field does not exchange energy with the photons, so the black body cools adiabatically: T0 (1 + z)."""
    return {"T_K": ctx.constants["T_cmb"] * (1 + np.asarray(inputs["z"], dtype=float))}


@observable("cosmo.primordial_spectrum")
def primordial_spectrum(inputs, ctx):
    raise Abstain("a statement about the dark energy today; the conjecture's consequences for inflation are not implemented")


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("the conjecture bounds the slope of the potential, not its height: the density of the dark energy is fitted (through Omega_m and flatness), not predicted")
