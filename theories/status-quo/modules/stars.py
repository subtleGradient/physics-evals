"""A cold star held up by its electrons (evals/cross): Chandrasekhar's mass-radius relation.

Three pieces of the status quo enter one equation:

  the exclusion principle   electrons fill momentum states up to the Fermi momentum p_F, two per
                            cell h^3, so n_e = (m_e c / hbar)^3 x^3 / (3 pi^2) with x = p_F / (m_e c);
  special relativity        each has energy m_e c^2 sqrt(1 + x^2), which gives the pressure P(x) of
                            the degenerate gas at any x (not the two power laws that are its limits);
  Newtonian gravity         dP/dr = -G m(r) rho / r^2, dm/dr = 4 pi r^2 rho, with the mass in the
                            nuclei: rho = mu_e m_u n_e, mu_e nucleons per electron.

For this equation of state dP = n_e m_e c^2 d sqrt(1 + x^2), so with w = sqrt(1 + x^2) - 1, the
kinetic energy at the Fermi surface over m_e c^2, hydrostatic equilibrium is

    dw/dr = -G mu_e m_u m / (m_e c^2 r^2),      dm/dr = 4 pi r^2 mu_e m_u n_e(w),

and in the units  LENGTH = sqrt(3 pi hbar^3 / (4 G m_e^2 c)) / (mu_e m_u),
MASS = m_e c^2 LENGTH / (G mu_e m_u)  it has no constant left:

    dw/ds = -q / s^2,      dq/ds = s^2 (w (w + 2))^(3/2).

The surface is where w = 0.  The star is fixed by w at the centre; the module finds the central
value that gives the requested mass.  The mass grows with the central value and tends to a finite
limit (Chandrasekhar's), above which there is no solution and the module declines.

What is left out, all of it computable in the status quo and none of it computed here: the
temperature (a real white dwarf has a hot, non-degenerate envelope and is larger), the Coulomb
energy of the lattice of nuclei, the Thomas-Fermi correction, inverse beta decay at high density,
and general relativity (which lowers the limiting mass slightly).  No number is fitted.
"""
import math

from pe_theory import Abstain, observable

CENTRAL_W_RANGE = (10.0 ** -9, 10.0 ** 4)     # kinetic energy at the centre over m_e c^2: bracket of the search
STEPS = 400                                  # Runge-Kutta steps over the estimated radius (more are taken near the surface)
SURFACE = 10.0 ** -9                          # stop where w has fallen to this fraction of its central value
BISECTIONS = 60


def electron_density(w):
    """x^3 = (w (w + 2))^(3/2): the electron density in units of (m_e c / hbar)^3 / (3 pi^2)."""
    x_squared = w * (w + 2.0)
    return x_squared * math.sqrt(x_squared)


def derivatives(s, w, q):
    return -q / (s * s), s * s * electron_density(max(w, 0.0))


def structure(central_w):
    """(radius, mass) in the units of the module docstring for a given w at the centre.

    Fourth-order Runge-Kutta from a series start at the centre.  Near the surface the step is
    kept below half the distance at which w would reach zero at its present slope, and the last
    sliver (w below SURFACE of its central value) is crossed with that slope."""
    source = electron_density(central_w)
    scale = math.sqrt(6.0 * central_w / source)          # radius if the density stayed at its central value
    step = scale / STEPS
    s = step / 8.0
    w = central_w - source * s * s / 6.0                  # series: w = w_c - source s^2/6, q = source s^3/3
    q = source * s ** 3 / 3.0
    while w > SURFACE * central_w:
        h = min(step, w * s * s / (2.0 * q))
        dw1, dq1 = derivatives(s, w, q)
        dw2, dq2 = derivatives(s + h / 2.0, w + h * dw1 / 2.0, q + h * dq1 / 2.0)
        dw3, dq3 = derivatives(s + h / 2.0, w + h * dw2 / 2.0, q + h * dq2 / 2.0)
        dw4, dq4 = derivatives(s + h, w + h * dw3, q + h * dq3)
        s, w, q = (s + h,
                   w + h * (dw1 + 2.0 * dw2 + 2.0 * dw3 + dw4) / 6.0,
                   q + h * (dq1 + 2.0 * dq2 + 2.0 * dq3 + dq4) / 6.0)
    return s + max(w, 0.0) * s * s / q, q


def units(mu_e, constants):
    """(LENGTH in metres, G * MASS in m^3/s^2) of the module docstring."""
    nucleus_mass_per_electron = mu_e * constants["m_u"]
    length = math.sqrt(3.0 * math.pi * constants["hbar"] ** 3
                       / (4.0 * constants["G"] * constants["m_e"] ** 2 * constants["c"])) / nucleus_mass_per_electron
    return length, constants["m_e"] * constants["c"] ** 2 * length / nucleus_mass_per_electron


def limiting_mass_msun(mu_e, constants):
    """The mass at the upper end of the bracket of central values, in solar masses: the
    limiting mass to within the distance of that end from infinity."""
    _, gm_unit = units(mu_e, constants)
    return structure(CENTRAL_W_RANGE[1])[1] * gm_unit / constants["GM_sun"]


def cold_radius_rsun(mass_msun, mu_e, constants):
    """Radius in solar radii of the zero-temperature star of the given mass, or None if the mass
    is outside the range the bracket of central values reaches."""
    length, gm_unit = units(mu_e, constants)
    wanted = mass_msun * constants["GM_sun"] / gm_unit
    low, high = (math.log(value) for value in CENTRAL_W_RANGE)
    if not structure(math.exp(low))[1] < wanted < structure(math.exp(high))[1]:
        return None
    for _ in range(BISECTIONS):
        middle = (low + high) / 2.0
        if structure(math.exp(middle))[1] < wanted:
            low = middle
        else:
            high = middle
    return structure(math.exp((low + high) / 2.0))[0] * length / constants["R_sun"]


@observable("star.white_dwarf_radius")
def white_dwarf_radius(inputs, ctx):
    mass, mu_e = inputs["mass_msun"], inputs["nucleons_per_electron"]
    if mass <= 0 or mu_e <= 0:
        raise Abstain("mass and nucleons per electron must be positive")
    radius = cold_radius_rsun(mass, mu_e, ctx.constants)
    if radius is None:
        limit = limiting_mass_msun(mu_e, ctx.constants)
        if mass >= limit:
            raise Abstain(f"no cold equilibrium: the mass is at or above the limiting mass of a star held up by "
                          f"degenerate electrons ({limit:.3f} solar masses for this composition)")
        raise Abstain("mass below the range of the search; at such masses the Coulomb energy left out here decides the radius")
    return {"radius_rsun": radius}
