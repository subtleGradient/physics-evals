"""The phonon force near single stars: the solar system and wide binaries.

Berezhiani and Khoury (arXiv:1507.01019v2, Sec. 5.3, PDF p.22-23): the condensate keeps its coherence only
where the superfluid velocity stays below the critical velocity, their (80).  Around the Sun, with the
critical velocity set by the Milky Way at the Sun's place, this holds only at

    r >> 250 AU (m / eV)^(-1/3) (Lambda / meV)^(-5/9)                                  (their Eq. 86)

"which is larger than the solar system".  Inside, "the condensate is replaced by a phase of normal DM"
and there is no phonon force.  With the row's m = 0.6 eV and Lambda = 0.2 meV the radius is 725 AU.

Consequences computed here:

  * the Sun's field at the planets is not distorted by the Galaxy's: no phonon field exists there to carry
    a MOND-like external-field effect.  Quadrupole zero;
  * two stars some tens of thousands of AU apart are each far outside the other's 725 AU, so the phonon
    force acts between them.  The paper does not discuss this case; what follows is this repository's
    inference from the row's force law, and the observable is marked 'stated: false'.

The phonon force obeys the deep-regime equation div(|grad phi| grad phi) = a0 4 pi G rho_b, whose solution
around an isolated mass is sqrt(a0 g_N) (modules/galaxies.py).  It is nonlinear, so the Galaxy's own phonon
field a_e at the Sun's place weakens the phonon force inside a small system.  Linearizing about a uniform
a_e, the sphere-averaged radial phonon force of a point mass is g_N (a0 / a_e) atan(sqrt L) / sqrt L with
L = d ln mu / d ln a = 1 for mu = a / a0 (the aquadratic external-field formula, Banik et al.,
arXiv:2311.03436, Eq. 38): g_N (pi/4) a0 / a_e.  Newton's attraction adds linearly:

    boost = 1 + (pi / 4) a0 / a_e .

a_e is found from the total acceleration g_e the eval gives, g_e = g_b + sqrt(a0 g_b) with g_b the Newtonian
pull of the Galaxy's visible matter and a_e = sqrt(a0 g_b).  The condensate's own gravity at the Sun's place
is left out of g_e; including it lowers a_e and raises the boost.
"""
import math

from pe_theory import observable

import medium

KILO = 1.0e3
COHERENCE_AU = 250.0                 # Eq. (86), for the Sun in the Milky Way


def coherence_radius_au(ctx):
    return COHERENCE_AU * ctx.parameters["m_eV"] ** (-1.0 / 3.0) * ctx.parameters["Lambda_meV"] ** (-5.0 / 9.0)


def galactic_phonon_acceleration(total, a0):
    """a_e = sqrt(a0 g_b) with g_b + sqrt(a0 g_b) = total."""
    root = 0.5 * (math.sqrt(a0 + 4.0 * total) - math.sqrt(a0))        # sqrt(g_b)
    return math.sqrt(a0) * root


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    if inputs["separation_max_kau"] * KILO <= coherence_radius_au(ctx):
        return {"gravity_boost": 1.0}
    a0 = medium.critical_acceleration(ctx)
    return {"gravity_boost": 1.0 + 0.25 * math.pi * a0 / galactic_phonon_acceleration(inputs["external_acceleration_m_s2"], a0)}


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    """No phonon field within the coherence radius of the Sun, hence no nonlinear coupling of the Sun's field
    to the Galaxy's at the planets; gravity itself is general relativity, which is linear there."""
    return {"quadrupole_s2": 0.0}
