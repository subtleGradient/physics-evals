"""Conformal gravity near single stars: wide binaries, the planets, the Galaxy's pull inside the solar system.

Mannheim and O'Brien (arXiv:1011.3495v4, Eq. 8, PDF p.4): "a given local gravitational source generates a
gravitational potential V*(r) = -beta* c^2 / r + gamma* c^2 r / 2 per unit solar mass", with
beta* = G M_sun / c^2.  The potentials of the sources add (their galaxy fits sum them over the stars), so
the theory is linear in the weak field and has no external-field effect.  Besides the local potentials
there are two global ones centred on each galaxy, gamma_0 c^2 R / 2 and -kappa c^2 R^2 (same paper, PDF p.1).

  * A star's linear term adds the constant acceleration N* gamma* c^2 / 2 towards it: 2.4e-22 m/s^2 per solar
    mass, against Newton's G M / r^2.
  * The Galaxy's global linear potential has a tide at the Sun's place: its gradient has the constant size
    gamma_0 c^2 / 2 and turns with direction, so across the line to the Galactic centre it changes by
    (gamma_0 c^2 / 2) / R0 per unit length and along it not at all.  Written as the eval's quadrupole,
    Q2 = gamma_0 c^2 / (2 R0).  The quadratic global potential is isotropic and has no quadrupole.  The
    linear potentials of the Galaxy's own stars add a tide of the same order, which is left out: the eval
    gives no mass for the Galaxy.

The critiques in the upload folder dispute that the theory has this Newtonian limit at all (Flanagan,
arXiv:astro-ph/0605504; Yoon, arXiv:1305.0163).  This module computes what the theory's authors state.
"""
from pe_theory import observable

KILO = 1.0e3


def linear_acceleration_per_solar_mass(ctx):
    return 0.5 * ctx.parameters["gamma_star_per_m"] * ctx.constants["c"] ** 2


@observable("binary.gravity_boost")
def gravity_boost(inputs, ctx):
    """[beta* c^2 / r^2 + gamma* c^2 / 2] / [beta* c^2 / r^2] = 1 + gamma* c^2 r^2 / (2 G M_sun), whatever the
    masses (both terms scale with the number of solar masses), at the widest separation."""
    separation = inputs["separation_max_kau"] * KILO * ctx.constants["au"]
    return {"gravity_boost": 1.0 + linear_acceleration_per_solar_mass(ctx) * separation ** 2 / ctx.constants["GM_sun"]}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    solar_masses = inputs["gm_m3_s2"] / ctx.constants["GM_sun"]
    return {"extra_acceleration_m_s2": solar_masses * linear_acceleration_per_solar_mass(ctx)}


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    distance = ctx.parameters["sun_galactocentric_radius_kpc"] * KILO * ctx.constants["pc"]
    return {"quadrupole_s2": 0.5 * ctx.parameters["gamma_0_per_m"] * ctx.constants["c"] ** 2 / distance}
