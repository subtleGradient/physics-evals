"""P6 for a bound system inside a galaxy: the Sun, and a pair of stars, in the field of the Galaxy.

The reading (README, "P6 inside a galaxy's field", committed before this file): g_N in P6 is the TOTAL
Newtonian field of visible matter.  With g = -grad(Phi) the dark density of P6 is

    rho = -div[(nu(|g_N|/a0) - 1) g_N] / (4 pi G)                                            (1)

(the README's formula takes g_N positive toward the matter).  Around a mass M at the origin,

    g_N = -(G M / r^2) r_hat + g_Ne e_hat,        nu(g_Ne/a0) g_Ne = g_e,                    (2)

with e_hat the unit vector along the Galaxy's field, uniform over the region, g_e the acceleration with which
the system falls toward the Galactic centre (an input) and g_Ne the part of it that the Galaxy's visible matter
gives by Newton's law: (2b) is P6 applied to the Galaxy at the Sun's place, taken as spherical there.  Equation
(1) is the source term of Milgrom's quasi-linear MOND (2010) and everything below is known from it; the chain
is written out because the row must answer from its own postulate.  Nothing is fitted and no number is new.

A. THE SUN'S QUADRUPOLE.  The density (1) is not spherical: |g_N| depends on xi = cos(angle to e_hat).  It is
negligible near the Sun (nu - 1 = exp(-sqrt(g_N/a0)) to leading order; at Saturn the exponent is -860) and sits
around and beyond r_M = sqrt(G M / a0), 8200 AU for this row's a0.  The planets are far inside it.  For a point
x inside a density, the potential's l = 2 part is (interior multipole expansion, axial symmetry about e_hat)

    Phi_2(x) = -G |x|^2 P2(cos theta) * Integral d^3r rho(r) P2(xi) / r^3 .                  (3)

The eval writes Phi = -GM/r - (Q2/2) x^i x^j (e_i e_j - delta_ij/3) = -GM/r - (Q2/3) |x|^2 P2(cos theta), so

    Q2 = 3 G Integral d^3r rho P2(xi) / r^3 .                                                (4)

Insert (1) and integrate by parts (the surface terms vanish: nu - 1 is exponentially small at the Sun; at
infinity the field tends to the uniform (nu_e - 1) g_Ne e_hat, whose product with grad(P2/r^3), an l = 3
harmonic, has no angular mean, and the remainder falls as r^-4):

    Q2 = (3 / 4 pi) Integral d^3r (nu - 1) g_N . grad(P2(xi) / r^3)
       = (9/2) Integral_0^inf dr / r^2  Integral_-1^1 d(xi)  (nu - 1) [ (G M / r^2 - g_Ne xi) P2(xi) + g_Ne xi (1 - xi^2) ],     (5)
    |g_N|^2 = (G M / r^2)^2 + g_Ne^2 - 2 (G M / r^2) g_Ne xi .

With v^2 = G M / (r^2 a0) and xi -> -xi, (5) is Q2 = -(3/2) q a0^(3/2) / sqrt(G M) with Milgrom's q as printed in
Hees et al. 2016 (arXiv:1510.01369, Eqs. 10-12): the same integral, reached here from (1), (3) and (4).  It is
evaluated below in ln r.  derivations/13_galactic_field.py checks (5) against (4) done without the
integration by parts, and against the reviewer's independent number.

Left out: the ordinary tide of the Galaxy (g_e / R_0, about 1e-30 1/s^2, four orders below the result; the
status quo's answer) and the difference between the Galaxy's real mass distribution and a sphere in (2b).

B. TWO STARS.  The inward radial gravity averaged over a sphere of radius r about the pair is Newton's plus
G M_d(<r) / r^2, with M_d the dark mass of (1) inside the sphere.  By Gauss's theorem that is the flux of
(nu - 1) g_N:

    <g_r> / g_Ni = (1/2) Integral_-1^1 d(xi) nu(|g_N|/a0) (g_Ni + g_Ne xi) / g_Ni ,   g_Ni = G M / r^2.       (6)

(6) is the integral the row 'mond' already has in modules/external_field.py (its boost(); Banik et al. 2024,
arXiv:2311.03436, Eq. 15).  It is not typed again: that function and its root-finder for (2b) are BORROWED and
called with this row's nu and this row's a0.  The cell is MOND's integral with a0 from Lambda.
"""
import math

import numpy as np
from pe_theory import borrow, observable

import medium

mond_field = borrow("mond", "modules/external_field.py", exclude=["binary.internal_acceleration_ratio"])

COSINE, COSINE_WEIGHT = np.polynomial.legendre.leggauss(128)
NODE, NODE_WEIGHT = np.polynomial.legendre.leggauss(16)


def galaxy_newtonian_field(g_external, a0):
    """(2b): the g_Ne with nu(g_Ne/a0) g_Ne = g_external.  y nu(y) increases with y; bisection in y."""
    target = g_external / a0
    low, high = 0.0, max(target, 1.0)
    for _ in range(120):
        middle = 0.5 * (low + high)
        if middle * float(medium.response(middle)) < target:
            low = middle
        else:
            high = middle
    return 0.5 * (low + high) * a0


def excess_of(y):
    """nu(y) - 1 = exp(-sqrt y) / (1 - exp(-sqrt y)), without cancellation (as medium.excess)."""
    root = np.sqrt(np.maximum(y, np.finfo(float).tiny))
    return np.exp(-root) / -np.expm1(-root)


def quadrupole(gm, g_newton_external, a0, inner=1.0e-2, outer=1.0e4, panels_per_efold=6):
    """Equation (5), in 1/s^2.  r runs from inner to outer in units of r_M = sqrt(gm/a0), in panels of ln r.
    Inside 'inner' the integrand is below exp(-100); beyond 'outer' it falls as r^-4 (the remainder is 1e-12)."""
    r_m = math.sqrt(gm / a0)
    edges = np.linspace(math.log(inner), math.log(outer), int(panels_per_efold * math.log(outer / inner)) + 1)
    xi = COSINE[None, :]
    legendre = 0.5 * (3.0 * xi ** 2 - 1.0)
    total = 0.0
    for left, right in zip(edges[:-1], edges[1:]):
        log_r = 0.5 * (right - left) * NODE + 0.5 * (right + left)
        weight = 0.5 * (right - left) * NODE_WEIGHT
        r = r_m * np.exp(log_r)[:, None]
        g_sun = gm / r ** 2
        magnitude = np.sqrt(g_sun ** 2 + g_newton_external ** 2 - 2.0 * g_sun * g_newton_external * xi)
        bracket = (g_sun - g_newton_external * xi) * legendre + g_newton_external * xi * (1.0 - xi ** 2)
        # dr / r^2 = d(ln r) / r
        total += float(np.sum(weight[:, None] * COSINE_WEIGHT[None, :] * excess_of(magnitude / a0) * bracket / r))
    return 4.5 * total


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    a0 = medium.critical_acceleration(ctx)
    g_newton_external = galaxy_newtonian_field(inputs["external_field_m_s2"], a0)
    return {"quadrupole_q2_s2": quadrupole(inputs["gm_m3_s2"], g_newton_external, a0)}


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    a0 = medium.critical_acceleration(ctx)
    external = mond_field.newtonian_equivalent(inputs["external_field_m_s2"] / a0, medium.response)
    internal = np.atleast_1d(np.asarray(inputs["internal_newtonian_acceleration_m_s2"], dtype=float)) / a0
    return {"log10_acceleration_ratio": [float(np.log10(mond_field.boost(value, external, medium.response))) for value in internal]}
