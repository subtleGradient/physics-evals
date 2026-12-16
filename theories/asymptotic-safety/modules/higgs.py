"""The Higgs mass from asymptotic safety (Shaposhnikov and Wetterich 2010).

Claim.  If gravity is asymptotically safe and the Standard Model holds with no new physics up to the
Planck scale, then above the Planck scale the gravitational contribution to the running of the
Higgs quartic coupling lambda drives it to its fixed-point value, which for the sign of the
gravitational anomalous dimension the authors argue for is

    lambda(M_Planck) = 0          (and, as a consequence, beta_lambda(M_Planck) close to 0).

Below the Planck scale gravity decouples and lambda runs as in the Standard Model.  The Higgs mass
is then not a free parameter: it follows from the top mass and the gauge couplings.

What is computed here, and to what order.

  1. Couplings at the matching scale mu0 = m_t(m_t), the running top mass:
       v      = (sqrt(2) G_F)^(-1/2)                                  tree level
       g2, g' = e / sin(theta), e / cos(theta), with e^2 = 4 pi alpha and the mixing angle from
                sin^2 cos^2 = pi alpha / (sqrt(2) G_F m_Z^2)          tree level, alpha at zero momentum;
                their running to mu0 is neglected (using the measured W mass instead moves m_H by 0.05 GeV)
       g3     from alpha_s(m_Z), a declared measured number, run to mu0 at two loops with five flavours
       y_t    = sqrt(2) m_t(m_t) / v, with m_t(m_t) from the pole mass by the QCD relation through
                three loops (two loops analytic; the three-loop coefficient is a declared number)
     Electroweak corrections to the matching of y_t are NOT included.
  2. Running from mu0 to M_Planck = sqrt(hbar c^5 / G): two-loop Standard-Model renormalization-group
     equations for g', g2, g3, y_t and lambda (top Yukawa only; the other Yukawas are dropped).
  3. lambda(mu0) is found by bisection so that lambda(M_Planck) = 0.
  4. m_H = sqrt(2 lambda(mu0)) v: TREE-LEVEL matching of lambda to the pole mass.

The theory's own uncertainty is returned as sigma, the quadrature sum of
  - matching: half the spread of sqrt(2 lambda(mu)) v for mu between mu0/2 and 2 mu0 along the solution
    (the one-loop matching of lambda, not done here, is of this size);
  - the measured top mass and alpha_s(m_Z), through their declared errors;
  - the choice of the boundary scale: M_Planck against the reduced Planck mass M_Planck / sqrt(8 pi).
The state of the art (three-loop running, two-loop matching: Degrassi et al. 2012, Buttazzo et al.
2013) is more precise than this by about a factor of ten; it is not reproduced here.

Conventions: V = lambda |H|^4, m_H^2 = 2 lambda v^2, v = 246 GeV; beta = d(coupling)/d ln(mu).
The coefficients below are the published two-loop beta functions of the Standard Model (Machacek
and Vaughn 1983-85; Ford, Jack and Jones 1992; as collected by Buttazzo et al. 2013), typed from
memory and checked only for consistency between two normalizations of the hypercharge coupling.
"""
import math

import numpy as np
from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

LOOP = 1.0 / (16.0 * math.pi ** 2)
ZETA_3 = sum(1.0 / n ** 3 for n in range(1, 200000))


def betas(t, y):
    """Two-loop Standard-Model beta functions for (g', g2, g3, y_t, lambda) against ln(mu)."""
    g1, g2, g3, yt, lam = y
    a1, a2, a3, at = g1 * g1, g2 * g2, g3 * g3, yt * yt
    d_g1 = g1 ** 3 * (41 / 6 * LOOP + LOOP ** 2 * (199 / 18 * a1 + 9 / 2 * a2 + 44 / 3 * a3 - 17 / 6 * at))
    d_g2 = g2 ** 3 * (-19 / 6 * LOOP + LOOP ** 2 * (3 / 2 * a1 + 35 / 6 * a2 + 12 * a3 - 3 / 2 * at))
    d_g3 = g3 ** 3 * (-7 * LOOP + LOOP ** 2 * (11 / 6 * a1 + 9 / 2 * a2 - 26 * a3 - 2 * at))
    d_yt = yt * (LOOP * (9 / 2 * at - 17 / 12 * a1 - 9 / 4 * a2 - 8 * a3)
                 + LOOP ** 2 * (-12 * at * at + at * (131 / 16 * a1 + 225 / 16 * a2 + 36 * a3 - 12 * lam)
                                + 1187 / 216 * a1 * a1 - 3 / 4 * a2 * a1 + 19 / 9 * a1 * a3 - 23 / 4 * a2 * a2
                                + 9 * a2 * a3 - 108 * a3 * a3 + 6 * lam * lam))
    one = 24 * lam * lam - 6 * at * at + 3 / 8 * (2 * a2 * a2 + (a2 + a1) ** 2) + lam * (12 * at - 9 * a2 - 3 * a1)
    two = (-312 * lam ** 3 - 144 * lam * lam * at - 3 * lam * at * at + 30 * at ** 3
           + 36 * lam * lam * (3 * a2 + a1) + lam * at * (80 * a3 + 45 / 2 * a2 + 85 / 6 * a1)
           - 73 / 8 * lam * a2 * a2 + 39 / 4 * lam * a2 * a1 + 629 / 24 * lam * a1 * a1
           - 32 * at * at * a3 - 8 / 3 * at * at * a1
           - 9 / 4 * at * a2 * a2 + 21 / 2 * at * a2 * a1 - 19 / 4 * at * a1 * a1
           + 305 / 16 * a2 ** 3 - 289 / 48 * a2 * a2 * a1 - 559 / 48 * a2 * a1 * a1 - 379 / 48 * a1 ** 3)
    return [d_g1, d_g2, d_g3, d_yt, LOOP * one + LOOP ** 2 * two]


def alpha_s_five_flavours(mu, alpha_mz, m_z):
    """alpha_s(mu) from alpha_s(m_Z), two-loop QCD running with five flavours."""
    flavours = 5
    b0, b1 = 11 - 2 * flavours / 3, 102 - 38 * flavours / 3

    def slope(t, alpha):
        return [-alpha[0] ** 2 / (2 * math.pi) * (b0 + b1 * alpha[0] / (4 * math.pi))]
    return solve_ivp(slope, [math.log(m_z), math.log(mu)], [alpha_mz], rtol=1e-10, atol=1e-12).y[0, -1]


def running_top_mass(pole, alpha_mz, m_z, three_loop):
    """m_t(m_t) in the MS-bar scheme from the pole mass: M / m(m) = 1 + (4/3) a + K2 a^2 + K3 a^3,
    a = alpha_s(m)/pi, with five light flavours.  K2 is the analytic two-loop coefficient (Gray,
    Broadhurst, Grafe and Schilcher 1990); K3 is the declared three-loop number."""
    light = 5
    k2 = 307 / 32 + math.pi ** 2 / 3 + math.pi ** 2 / 9 * math.log(2) - ZETA_3 / 6 - light * (71 / 144 + math.pi ** 2 / 18)
    mass = pole
    for _ in range(50):
        a = alpha_s_five_flavours(mass, alpha_mz, m_z) / math.pi
        mass = pole / (1 + 4 / 3 * a + k2 * a * a + three_loop * a ** 3)
    return mass


def planck_mass_gev(ctx):
    c = ctx.constants["c"]
    return math.sqrt(ctx.constants["hbar"] * c ** 5 / ctx.constants["G"]) / ctx.constants["eV"] / 1e9


def solve(ctx, top_pole, alpha_mz, boundary_gev):
    """Returns (m_H from matching at mu0, at mu0/2, at 2 mu0, beta_lambda at the boundary, mu0)."""
    constants = ctx.constants
    v = 1 / math.sqrt(math.sqrt(2) * constants["G_F"])
    m_z = constants["m_Z"]
    electric = math.sqrt(4 * math.pi * constants["alpha"])
    product = math.pi * constants["alpha"] / (math.sqrt(2) * constants["G_F"] * m_z ** 2)      # sin^2 cos^2 of the mixing angle
    sine_squared = (1 - math.sqrt(1 - 4 * product)) / 2
    mu0 = running_top_mass(top_pole, alpha_mz, m_z, ctx.parameters["qcd_pole_mass_three_loop"])
    start = [electric / math.sqrt(1 - sine_squared), electric / math.sqrt(sine_squared),
             math.sqrt(4 * math.pi * alpha_s_five_flavours(mu0, alpha_mz, m_z)), math.sqrt(2) * mu0 / v]
    span = [math.log(mu0), math.log(boundary_gev)]

    def quartic_at_boundary(quartic):
        return solve_ivp(betas, span, start + [quartic], rtol=1e-9, atol=1e-12).y[4, -1]

    weak, strong = 0.05, 0.2            # bracket of lambda(mu0): Higgs masses of 78 and 156 GeV at tree level
    if quartic_at_boundary(weak) * quartic_at_boundary(strong) > 0:
        raise Abstain("no solution of lambda(M_Planck) = 0 between the brackets")
    quartic = brentq(quartic_at_boundary, weak, strong, xtol=1e-10)
    up = solve_ivp(betas, span, start + [quartic], rtol=1e-9, atol=1e-12).y[:, -1]
    slope_at_boundary = betas(0.0, up)[4]
    masses = [math.sqrt(2 * quartic) * v]
    for factor in (0.5, 2.0):
        there = solve_ivp(betas, [math.log(mu0), math.log(factor * mu0)], start + [quartic], rtol=1e-9, atol=1e-12).y[4, -1]
        masses.append(math.sqrt(2 * there) * v)
    return masses[0], masses[1], masses[2], slope_at_boundary, mu0


def higgs_mass(ctx):
    """(m_H, sigma, parts): the prediction and the pieces of its uncertainty, GeV."""
    p = ctx.parameters
    top, alpha_mz, planck = ctx.constants["m_t"], p["alpha_s_mz"], planck_mass_gev(ctx)
    central, low_scale, high_scale, slope, mu0 = solve(ctx, top, alpha_mz, planck)
    parts = {
        "matching": abs(low_scale - high_scale) / 2,
        "top mass": abs(solve(ctx, top + p["m_t_sigma_gev"], alpha_mz, planck)[0] - central),
        "alpha_s": abs(solve(ctx, top, alpha_mz + p["alpha_s_mz_sigma"], planck)[0] - central),
        "boundary scale": abs(solve(ctx, top, alpha_mz, planck / math.sqrt(8 * math.pi))[0] - central),
    }
    sigma = math.sqrt(sum(value ** 2 for value in parts.values()))
    return central, sigma, dict(parts, beta_lambda_at_planck=slope, mu0=mu0, planck_mass_gev=planck)


@observable("particle.mass")
def particle_mass(inputs, ctx):
    if inputs["particle"] != "H":
        raise Abstain("only the Higgs mass is predicted by the fixed-point condition; the other masses are not")
    mass, sigma, _ = higgs_mass(ctx)
    return {"mass_gev": mass}, {"sigma": {"mass_gev": sigma}}
