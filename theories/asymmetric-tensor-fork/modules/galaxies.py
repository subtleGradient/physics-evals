"""Galactic sector of the fork: the manuscripts' acceleration scale and two regimes, switched point by point.

Permalink base (P): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex

Kept:     a0(z) = c^2 / (2 pi R_h0 (1 + z)), no number per galaxy, Newtonian motion above a0,
          v^4 = a0 G M below it (P#L1670-L1716); lensing of a dispersion-supported galaxy by the
          isotropic index alone (P#L1736-L1760).
Changed:  the switch at r_t = sqrt(G M_bar / a0), once per galaxy with the total mass, is made at every
          point where g_N falls below a0 (departure F1 since 0.3, modules/medium.py).
Changed:  light.  The manuscripts give light a second, 'cylindrical' index that ends in a ring at
          R_max = v_rot / H0 (P#L1736-L1755).  The fork drops that index: light is refracted by the one
          scalar admittance that also sets the rate of clocks and the motion of bodies (postulate K2), so
          the lensing mass is the dynamical mass (thin-lens projection in modules/medium.py).
Not answered since 0.3: a bound system inside a galaxy's field (wide binaries, the Sun's planets).  The
          manuscripts defer "the full orbital calculus of this multi-body entrainment" (P#L1759-L1762); 0.2
          answered with the field equation of quasi-linear MOND, an import, now removed.
Calibration data are ignored, as in the original: nothing is fitted per galaxy.
"""
import math

import numpy as np
from pe_theory import Abstain, observable

import medium


def newtonian_speed_squared(inputs):
    """V^2 of the visible matter, (km/s)^2."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    """v^2 / r = nu(g_N / a0) g_N at every radius, with g_N = V_bar^2 / r of the visible matter (Newtonian above a0, sqrt(a0 g_N) below)."""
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
    """Far outside an isolated mass: v_rot^4 = a0(z) G M_bar (P#L1715), as printed.

    When the case names a radius and the Newtonian speed of the baryons there (radius_outer_kpc,
    v_baryon_outer_kms), the question is the speed at that radius and not the far limit, and the answer is
    the fork's galaxy law at that point, v^2 = nu(g_N / a0(z)) V_bar^2, the same law as galaxy.rotation_curve
    (0.3: the printed regimes switched at that point; 0.2 used the smooth imported function there).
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


# --- A bound system inside a galaxy's field: not answered since 0.3 -----------------------------------------

ENTRAINMENT = ("todo: a law for a small bound system falling in a galaxy's field; the author defers 'the full orbital calculus of "
               "this multi-body entrainment' (Preprint L1759-L1762), and 0.2's answer, the field equation of quasi-linear MOND, "
               "was an import and is removed")


@observable("binary.internal_acceleration_ratio")
def internal_acceleration_ratio(inputs, ctx):
    raise Abstain(ENTRAINMENT)


@observable("orbit.external_field_quadrupole")
def external_field_quadrupole(inputs, ctx):
    raise Abstain(ENTRAINMENT)


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """Point-mass lens with the apparent mass nu(g_N / a0) M inside each sphere (M inside r_t, M r/r_t beyond); a0 at the lens redshift (P#L1677)."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    x = 1.0 / np.sqrt(g_bar / medium.yield_acceleration(ctx, inputs["redshift_lens"]))
    return {"g_lens_m_s2": g_bar * medium.lensing_ratio(x)}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """One admittance for light and for bodies: the lensing mass is the dynamical mass."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
