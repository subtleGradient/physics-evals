"""Orbital decay of a neutron star-white dwarf binary in Brans-Dicke theory.  Additive module (helper
pk-gravity2b, session 3; added with the lead's permission, the row's owner is pk-dynamics).

Formula adopted, not re-derived: C. M. Will, arXiv:1403.7377, Eq. (112) (p.75) with Table 6 (p.63) and
Eq. (102) (p.65), for a circular orbit (e = 0, so F'(0) = kappa_1/12 and G(0) = 1):

    dP_b/dt = -(192 pi / 5) (2 pi alpha Mc f_b)^(5/3) kappa_1 / 12  -  8 pi zeta (2 pi mu f_b) S^2

    zeta  = 1 / (4 + 2 omega)
    alpha = 1 - zeta + zeta (1 - 2 s1)(1 - 2 s2)
    gamma-bar = -2 zeta (1 - 2 s1)(1 - 2 s2) / alpha
    S     = (s1 - s2) / sqrt(alpha)                       (p.82; S-minus of p.64 up to sign)
    kappa_1 = 12 + 5 gamma-bar - 5 zeta S^2 (3 + gamma-bar)   (+ terms in beta-bar, dropped: see below)

Mc is the chirp mass, mu the reduced mass, f_b the orbital frequency; masses in seconds.  The second term
is dipole radiation: it exists because the two bodies have different sensitivities s_A = d ln M_A / d ln phi.

What the row supplies beyond its coupling omega:
  - the white dwarf's sensitivity is set to zero ("the gravitational binding energy per unit mass of white
    dwarfs is of order 1e-4", Will p.74);
  - the neutron star's sensitivity is the declared parameter neutron_star_sensitivity = 0.2 ("depends on the
    mass and equation of state of the star and is typically of order 0.2", Will p.62).  It is not computed.
    The dipole term goes as its square.  No sigma is returned for it: the uncertainty is a factor, not an
    additive Gaussian, and at this row's coupling the verdict is the same for any value above 0.01;
  - the beta-bar terms of kappa_1 contain the second sensitivity s' of the neutron star, for which no
    number is on this machine; they are of order zeta^2 and are dropped (in Brans-Dicke lambda = 0).
    They affect the first term only, which at omega = 5 is 0.2% of the answer.

Why this row answers here and abstains on binary.orbital_decay: for two neutron stars the dipole term
depends on the DIFFERENCE of two unknown sensitivities of similar size, which can be anything from zero
up; for a neutron star and a white dwarf it depends on one sensitivity whose order of magnitude is known.
The input masses are used as the m_A of the formula; they differ from Will's by factors of alpha (3% at
omega = 5), far inside the factor carried by the sensitivity.
"""
import math

from pe_theory import Abstain, observable


def decay(inputs, ctx, sensitivity):
    if inputs.get("companion") != "white dwarf":
        raise Abstain("out of scope: only a weakly self-gravitating companion (sensitivity zero) is implemented")
    unit = ctx.constants["GM_sun"] / ctx.constants["c"] ** 3
    m1, m2 = inputs["pulsar_mass_msun"] * unit, inputs["companion_mass_msun"] * unit
    total = m1 + m2
    eta = m1 * m2 / total ** 2
    chirp, mu = eta ** 0.6 * total, eta * total
    f_b = 1.0 / (inputs["orbital_period_d"] * ctx.constants["day"])
    zeta = 1.0 / (4.0 + 2.0 * ctx.parameters["omega_bd"])
    s1, s2 = sensitivity, 0.0
    alpha = 1.0 - zeta + zeta * (1.0 - 2.0 * s1) * (1.0 - 2.0 * s2)
    gamma_bar = -2.0 * zeta * (1.0 - 2.0 * s1) * (1.0 - 2.0 * s2) / alpha
    s_squared = (s1 - s2) ** 2 / alpha
    kappa_1 = 12.0 + 5.0 * gamma_bar - 5.0 * zeta * s_squared * (3.0 + gamma_bar)
    quadrupole_like = -192.0 * math.pi / 5.0 * (2.0 * math.pi * alpha * chirp * f_b) ** (5.0 / 3.0) * kappa_1 / 12.0
    dipole = -8.0 * math.pi * zeta * (2.0 * math.pi * mu * f_b) * s_squared
    return quadrupole_like, dipole


@observable("binary.orbital_decay_from_masses")
def orbital_decay_from_masses(inputs, ctx):
    quadrupole_like, dipole = decay(inputs, ctx, ctx.parameters["neutron_star_sensitivity"])
    return {"orbital_period_derivative": quadrupole_like + dipole}
