"""The dark-matter superfluid of Berezhiani & Khoury (2015): its numbers and its static profile.

Dark matter is a light boson of mass m that condenses in galaxies.  In units hbar = c = 1 the
condensate's phonons theta have the Lagrangian

    P(X) = (2 Lambda (2m)^(3/2) / 3) X sqrt|X| ,

with X the chemical potential (minus m times the Newtonian potential, minus the kinetic energy
of the flow), and they couple to the baryon density as  -alpha (Lambda / M_Pl) theta rho_b.

Two consequences are computed here.

  * Around baryons, where the gradient of theta dominates X, the phonon equation is
    div(2 Lambda |grad theta| grad theta) = alpha Lambda rho_b / M_Pl, and the force it mediates
    on a baryon is sqrt(a0 g_N) in spherical symmetry, with a0 = alpha^3 Lambda^2 / M_Pl.
  * At rest, X is the chemical potential, the number density is dP/dX and the pressure is P,
    which gives the equation of state  P = rho^3 / (12 Lambda^2 m^6): a polytrope of index 1/2.
    A static halo is the Lane-Emden sphere of that index: it has a finite radius and a nearly flat core.

The paper is not on this machine.  The Lagrangian's form and the three numbers (m, Lambda, a0) are
written from memory of it and are declared as such in theory.yaml.
"""
import math

import numpy as np
from scipy.integrate import solve_ivp

INDEX = 1.0 / 2.0                      # polytropic index n: P = K rho^(1 + 1/n) = K rho^3


def critical_acceleration(ctx):
    """a0 = alpha^3 Lambda^2 / M_Pl, which the paper fixes by its choice of alpha."""
    return ctx.parameters["a0_m_s2"]


def reduced_planck_energy_ev(ctx):
    """M_Pl c^2 = sqrt(hbar c^5 / (8 pi G)), in eV."""
    k = ctx.constants
    return math.sqrt(k["hbar"] * k["c"] ** 5 / (8.0 * math.pi * k["G"])) / k["eV"]


def phonon_coupling(ctx):
    """alpha = (a0 M_Pl / Lambda^2)^(1/3); not used by any observable, reported in the README."""
    k = ctx.constants
    a0_ev = critical_acceleration(ctx) * k["hbar"] / (k["c"] * k["eV"])            # an acceleration as an energy
    scale_ev = ctx.parameters["Lambda_meV"] / 1e3
    return (a0_ev * reduced_planck_energy_ev(ctx) / scale_ev ** 2) ** (1.0 / 3.0)


def polytropic_constant(ctx):
    """K in P = K rho^3, SI units.

    n = dP/dX = Lambda (2m)^(3/2) X^(1/2) and rho = m n give X = rho^2 / (Lambda^2 (2m)^3 m^2), hence
    P = (2/3) Lambda (2m)^(3/2) X^(3/2) = (2/3) rho^3 / (Lambda^2 (2m)^3 m^3).  In SI a mass density is
    rho c^2 / (hbar c)^3 in energy^4 and a pressure P / (hbar c)^3, so K picks up c^6 (hbar c)^6.
    """
    k = ctx.constants
    mass = ctx.parameters["m_eV"] * k["eV"]
    scale = ctx.parameters["Lambda_meV"] / 1e3 * k["eV"]
    return (2.0 / 3.0) * k["c"] ** 6 * (k["hbar"] * k["c"]) ** 6 / (scale ** 2 * (2.0 * mass) ** 3 * mass ** 3)


def _lane_emden():
    """theta'' + (2/x) theta' + theta^n = 0, theta(0) = 1, integrated to its first zero."""
    start = 1e-6

    def slope(x, state):
        theta, rate = state
        return [rate, -max(theta, 0.0) ** INDEX - 2.0 * rate / x]

    def surface(x, state):
        return state[0]

    surface.terminal = True
    return solve_ivp(slope, [start, 10.0], [1.0 - start ** 2 / 6.0, -start / 3.0], events=surface,
                     dense_output=True, rtol=1e-11, atol=1e-13)


_SOLUTION = _lane_emden()
SURFACE = float(_SOLUTION.t_events[0][0])                                   # x_1 = 2.75...
_MASS_AT_SURFACE = float(-SURFACE ** 2 * _SOLUTION.y_events[0][0][1])       # -x_1^2 theta'(x_1)


def enclosed_fraction(fraction_of_radius):
    """M(<r) / M of the condensate at r / R (1 beyond the surface)."""
    u = np.clip(np.asarray(fraction_of_radius, dtype=float), 1e-6 / SURFACE, 1.0)
    x = u * SURFACE
    return -x ** 2 * _SOLUTION.sol(x.ravel())[1].reshape(x.shape) / _MASS_AT_SURFACE


def condensate(gm_halo, ctx):
    """(radius in m, central density in kg/m^3) of the static condensate of total mass gm_halo / G.

    Lane-Emden scaling: length^2 = (n + 1) K rho_c^(1/n - 1) / (4 pi G), M = 4 pi length^3 rho_c (-x_1^2 theta'_1).
    For n = 1/2 the length^2 is proportional to rho_c, so M is proportional to rho_c^((3 - n) / 2n) = rho_c^(5/2).
    """
    newton = ctx.constants["G"]
    stiffness = (INDEX + 1.0) * polytropic_constant(ctx) / (4.0 * math.pi * newton)          # length^2 / rho_c
    volume_power = 3.0 / 2.0                                                                  # length^3 = (length^2)^(3/2)
    central = (gm_halo / (4.0 * math.pi * newton * _MASS_AT_SURFACE * stiffness ** volume_power)) ** (2.0 * INDEX / (3.0 - INDEX))
    return SURFACE * math.sqrt(stiffness * central), central
