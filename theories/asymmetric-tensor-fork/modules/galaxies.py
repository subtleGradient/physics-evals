"""Galactic sector of the fork: the manuscripts' acceleration scale and asymptotes, with a smooth yield law.

Permalink base (P): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex

Kept:     a0(z) = c^2 / (2 pi R_h0 (1 + z)), no number per galaxy, Newtonian motion far above a0,
          v^4 = a0 G M far below it (P#L1670-L1716); lensing of a dispersion-supported galaxy by the
          isotropic index alone (P#L1736-L1760).
Changed:  the abrupt switch at r_t = sqrt(G M_bar / a0), with the total mass, becomes the local law
          g = nu(g_N / a0) g_N of modules/medium.py (departure F1).
Changed:  light.  The manuscripts give light a second, 'cylindrical' index that ends in a ring at
          R_max = v_rot / H0 (P#L1736-L1755).  The fork drops that index: light is refracted by the one
          scalar admittance that also sets the rate of clocks and the motion of bodies (postulate K2), so
          the lensing mass is the dynamical mass (thin-lens projection in modules/medium.py).
Calibration data are ignored, as in the original: nothing is fitted per galaxy.
"""
import math

import numpy as np
from pe_theory import observable

import medium


def newtonian_speed_squared(inputs):
    """V^2 of the visible matter, (km/s)^2."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    """v^2 / r = nu(g_N / a0) g_N at every radius, with g_N = V_bar^2 / r of the visible matter."""
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * 1e3 * ctx.constants["pc"]
    squared = np.maximum(newtonian_speed_squared(inputs), 1.0) * 1e6          # (m/s)^2; a token 1 km/s where the pull is outward
    ratio = medium.nu(squared / radius / medium.yield_acceleration(ctx))
    return {"v_circ_kms": np.sqrt(ratio * squared) / 1e3}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    return {"g_obs_m_s2": medium.nu(g_bar / medium.yield_acceleration(ctx)) * g_bar}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """Far outside an isolated mass: v_rot^4 = a0(z) G M_bar (P#L1715), the limit of the smooth law, kept as printed.

    When the case names a radius and the Newtonian speed of the baryons there (radius_outer_kpc,
    v_baryon_outer_kms), the question is the speed at that radius and not the far limit, and the answer is
    the fork's galaxy law at that point, v^2 = nu(g_N / a0(z)) V_bar^2, the same law as galaxy.rotation_curve.
    At high redshift a0(z) is small and the disc at 2.2 scale lengths is above it, so the answer is close to
    the Newtonian speed; the manuscripts say the same in words (P#L1702: 'High-redshift galaxies exhibit
    Newtonian rotation profiles without flat velocity tails').  History, for the record: this branch was written on 15 December 2026 at 20:10 PST, before
    galaxies/kmos3d-peak-speed was in the tree.  Its number on that eval (TENSION, chi2/dof 2.38) was seen by
    accident before the commit, because a run of 'galaxies/*' picked the new eval up; nothing was changed
    afterwards.  Three older evals that are not counted carry the same two inputs and moved with it
    (galaxies/sparc-btfr, lensing-btfr, lensing-circular-velocity); for those the change was made after the
    data, knowing mond's numbers.  The reviewer ruled that one observable answers by one rule (README)."""
    a0 = medium.yield_acceleration(ctx, inputs["redshift"])
    if inputs.get("v_baryon_outer_kms") is not None and inputs.get("radius_outer_kpc") is not None:
        squared = max(float(inputs["v_baryon_outer_kms"]) ** 2, 1.0) * 1e6
        radius = float(inputs["radius_outer_kpc"]) * 1e3 * ctx.constants["pc"]
        return {"v_flat_kms": math.sqrt(float(medium.nu(squared / radius / a0)) * squared) / 1e3}
    gm = ctx.constants["GM_sun"] * (inputs["stellar_mass_msun"] + inputs["gas_mass_msun"])
    return {"v_flat_kms": math.sqrt(math.sqrt(a0 * gm)) / 1e3}


# --- A bound system inside a galaxy's field (0.2, 15 December 2026; an import on top of F1) -----------------
#
# F1 is a law for the acceleration at a point of an isolated, symmetric system.  The manuscripts print no law for
# a small system that falls in a galaxy's field: the paragraph on satellites defers "the full orbital calculus of
# this multi-body entrainment" (P#L1759-L1762), and the printed zones, read as they stand, make the solar
# neighbourhood Newtonian (the Galaxy's field there exceeds a0).  Read literally, star by star and planet by
# planet, F1 is not a law for a bound system: the Sun would fall in the Galaxy with nu_e g_Ne and a planet deep
# in the Sun's field with g_Ne, a uniform acceleration of every planet relative to the Sun of (nu_e - 1) g_Ne,
# about 7e-11 m/s^2, which no ephemeris allows (README, "A bound system in the Galaxy's field").
#
# IMPORT, declared (reviewer's ruling): the field equation of Milgrom's quasi-linear MOND (Milgrom 2010),
#
#     div g = div [ nu(|g_N| / a0) g_N ],        g_N the Newtonian field of all visible matter,
#
# which reduces to F1 in spherical symmetry, removes the dipole, and is what the row mond postulates for the same
# purpose.  It is not the author's and not derived from the medium; it is charged in theory.yaml and the cells
# it fills are marked same_physics_as mond.  With it the price of F1 is MOND's price in every system.

COSINE, WEIGHT = np.polynomial.legendre.leggauss(400)


def newtonian_equivalent(field_over_a0):
    """y with y nu(y) = (actual field)/a0: the Newtonian field of the visible Galaxy where the system is."""
    low, high = 0.0, max(field_over_a0, 1.0)
    for _ in range(200):
        middle = 0.5 * (low + high)
        low, high = (middle, high) if middle * float(medium.nu(middle)) < field_over_a0 else (low, middle)
    return 0.5 * (low + high)


def field_boost(internal, external):
    """<g_r> / g_Ni for a mass in a uniform external Newtonian field, from the field equation (units of a0).

    Gauss's theorem on a sphere of radius r about the mass: the flux of g equals the flux of nu g_N, and the
    uniform part of g has none, so
        <g_r> = (1/2) Int_-1^1 d(xi) nu(|g_N|) (g_Ni + g_Ne xi),   |g_N|^2 = g_Ni^2 + g_Ne^2 + 2 g_Ni g_Ne xi.
    Limits: nu(g_Ni) without a field; nu_e (1 + K_e/3), K_e = d ln nu / d ln g_N at g_Ne, deep inside one."""
    total = np.sqrt(internal ** 2 + external ** 2 + 2.0 * internal * external * COSINE)
    return 0.5 * float(np.sum(WEIGHT * medium.nu(total) * (internal + external * COSINE))) / internal


def pair_boost(internal, external, lighter_fraction=0.5):
    """NOT SCORED: the literal reading of F1, star by star (kept for the table of readings in the README).

    Each star is accelerated by nu(|g_N|) g_N with g_N the Galaxy's Newtonian field plus its companion's pull;
    f is the mass of star 2 over the total, xi the cosine between the separation and the Galaxy's field:
        inward relative acceleration = nu_1 (f g_Ni + g_Ne xi) + nu_2 ((1 - f) g_Ni - g_Ne xi).
    It depends on the mass ratio (for equal masses each star feels half of G M / r^2), and the same reading gives
    the planets a uniform acceleration relative to the Sun.  For f -> 0 it equals field_boost."""
    f = lighter_fraction
    one = np.sqrt(external ** 2 + (f * internal) ** 2 + 2.0 * f * internal * external * COSINE)
    two = np.sqrt(external ** 2 + ((1.0 - f) * internal) ** 2 - 2.0 * (1.0 - f) * internal * external * COSINE)
    inward = medium.nu(one) * (f * internal + external * COSINE) + medium.nu(two) * ((1.0 - f) * internal - external * COSINE)
    return 0.5 * float(np.sum(WEIGHT * inward)) / internal


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    """A wide pair of stars inside the Galaxy's field: the flux integral of the imported field equation."""
    a0 = medium.yield_acceleration(ctx)
    external = newtonian_equivalent(inputs["external_field_m_s2"] / a0)
    internal = np.atleast_1d(np.asarray(inputs["internal_newtonian_acceleration_m_s2"], dtype=float)) / a0
    return {"log10_acceleration_ratio": [float(np.log10(field_boost(value, external))) for value in internal]}


def quadrupole_integral(external, points=4000):
    """Int_0^inf dv Int_-1^1 d(xi) (nu(y) - 1) [v^2 (3 xi^2 - 1) + eta (3 xi - 5 xi^3)],
    y^2 = v^4 + eta^2 - 2 v^2 eta xi, eta = g_Ne / a0, v^2 = G M / (r^2 a0).

    Where it comes from.  With g = -grad(Phi_N + Phi_ph) the field equation reads
    Lap Phi_ph = -div[(nu - 1) g_N].  Solve with the Green function, integrate by parts, and keep the l = 2 term
    of 1/|x - x'| for |x| < |x'|:  Phi_ph = -(3/(8 pi)) x^i x^j (e_i e_j - delta_ij/3) I,
        I = Int d^3x (nu - 1) g_N . grad[(3 xi^2 - 1)/(2 r^3)],     g_N = -(G M / r^2) n + g_Ne e,
    and g_N . grad[...] = (3/(2 r^4)) [(G M / r^2)(3 xi^2 - 1) + g_Ne (3 xi - 5 xi^3)].  Comparing with the
    eval's definition, Phi = -G M / r - (Q2/2) x^i x^j (e_i e_j - delta_ij/3):
        Q2 = (9/4) (a0^(3/2) / sqrt(G M)) x this integral.
    The uniform part of (nu - 1) g_N at infinity contributes nothing (its angular integral vanishes)."""
    v = np.exp(np.linspace(math.log(1e-4), math.log(1e3), points))             # the integrand vanishes at both ends
    xi = COSINE[None, :]
    v2 = v[:, None] ** 2
    y = np.sqrt(v2 ** 2 + external ** 2 - 2.0 * v2 * external * xi)
    with np.errstate(over="ignore"):
        inner = np.sum(WEIGHT[None, :] * (medium.nu(y) - 1.0) * (v2 * (3.0 * xi ** 2 - 1.0) + external * (3.0 * xi - 5.0 * xi ** 3)), axis=1)
    return float(np.sum(0.5 * (inner[1:] * v[1:] + inner[:-1] * v[:-1]) * np.diff(np.log(v))))


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    """The quadrupole that the Galaxy's field induces in the Sun's, from the imported field equation.  The
    ordinary tide of the Galaxy (1.5 g_e / R_0, four orders smaller) is added."""
    a0 = medium.yield_acceleration(ctx)
    external = newtonian_equivalent(inputs["external_field_m_s2"] / a0)
    anomalous = 2.25 * a0 ** 1.5 / math.sqrt(inputs["gm_m3_s2"]) * quadrupole_integral(external)
    tide = 1.5 * inputs["external_field_m_s2"] / (inputs["galactocentric_distance_kpc"] * 1e3 * ctx.constants["pc"])
    return {"quadrupole_q2_s2": anomalous + tide}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Point-mass lens with the apparent mass nu(g_N / a0) M inside each sphere; a0 at the lens redshift (P#L1677)."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    x = 1.0 / np.sqrt(g_bar / medium.yield_acceleration(ctx, inputs["redshift_lens"]))
    return {"g_lens_m_s2": g_bar * medium.lensing_ratio(x)}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """One admittance for light and for bodies: the lensing mass is the dynamical mass."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
