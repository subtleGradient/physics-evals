"""Galactic sector of the Asymmetric Metric-Tensor model, as the manuscripts state it.

Source: Preprint Sect. 11.6 "Proposed Resolution: Elastic Metric Tension", steps 7 and 9,
and the Cheat Sheet box "Galactic Kinematics & Shear".  Permalink base (P):
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex
Cheat Sheet (C):
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex

What is stated, and implemented here without repair:

  a0(z) = c^2 / (2 pi R_h0 (1 + z))                     yield acceleration            P#L1670-L1677, C#L250
  Zone 1, r < r_t:  Newtonian rotation of the baryons   "free rotational state
                                                         structured by Newtonian
                                                         gravity"                     P#L1681-L1682, P#L1555-L1564
  r_t = sqrt(G M_bar / a0(z))                           transition radius, with the
                                                         total baryonic mass          P#L1693-L1696
  Zone 2, r_t <= r <= R_max:  v_rot^4 = a0(z) G M_bar    rigid plug flow, flat         P#L1711-L1716
  R_max = v_rot / H0,  H0 = c / R_h0                     terminal boundary             P#L1704-L1708
  lensing: n_iso = (1 - 2 G M_bar / (r c^2))^-1,
           n_cyl = (1 - 2 (v_rot/c)^2 ln(R_max / r))^-1,
           deflection ~ Int (grad n_iso + sin(I) grad n_cyl) dl,
           anomalous part zero beyond R_max              stress birefringence          P#L1736-L1755

The manuscripts fit nothing per galaxy, so calibration data are not used.
The switch from Zone 1 to Zone 2 is abrupt in the text and is abrupt here.
"""
import math

import numpy as np
from pe_theory import observable


def yield_acceleration(ctx, redshift=0.0):
    """a0(z) in m/s^2.  P#L1677: 'a_0(z) = c^2 / [2 pi R_{h,0} (1+z)]'."""
    hubble_radius = ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"]
    return ctx.constants["c"] ** 2 / (2.0 * math.pi * hubble_radius * (1.0 + redshift))


def newtonian_speed_squared(inputs):
    """V^2 of the visible matter, (km/s)^2 (Zone 1)."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    """Newtonian inside r_t = sqrt(G M_bar / a0), flat at (a0 G M_bar)^(1/4) outside.  M_bar is the total
    baryonic mass of the galaxy, as in the text: stars at the adopted mass-to-light ratios plus gas."""
    bulge = inputs["bulge_luminosity_1e9lsun"]
    stars = inputs["upsilon_disk"] * (inputs["luminosity_1e9lsun"] - bulge) + inputs["upsilon_bulge"] * bulge
    gm = ctx.constants["GM_sun"] * 1e9 * (stars + inputs["helium_factor"] * inputs["hi_mass_1e9msun"])
    a0 = yield_acceleration(ctx)
    transition_kpc = math.sqrt(gm / a0) / (1e3 * ctx.constants["pc"])
    plateau = math.sqrt(math.sqrt(a0 * gm)) / 1e3
    radius = np.asarray(inputs["radius_kpc"], dtype=float)
    inner = np.sqrt(np.maximum(newtonian_speed_squared(inputs), 1.0))
    return {"v_circ_kms": np.where(radius < transition_kpc, inner, plateau)}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    """Point-mass reading of the same statement: where g_bar > a0 the motion is Newtonian (C#L1359);
    beyond, v^2 = sqrt(a0 G M) is constant, so g = v^2 / r = sqrt(a0 g_bar)."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    a0 = yield_acceleration(ctx)
    return {"g_obs_m_s2": np.where(g_bar > a0, g_bar, np.sqrt(a0 * g_bar))}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """v_rot^4 = a0(z) G M_bar (P#L1715), with a0(z) = a0 / (1 + z)."""
    gm = ctx.constants["GM_sun"] * (inputs["stellar_mass_msun"] + inputs["gas_mass_msun"])
    return {"v_flat_kms": math.sqrt(math.sqrt(yield_acceleration(ctx, inputs["redshift"]) * gm)) / 1e3}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """4 G DeltaSigma of the stated refractive index, for a stack of randomly oriented rotating discs.

    n_iso - 1 = 2 G M / (r c^2) is the full relativistic index of a point mass: 4 G DeltaSigma = (4/pi) g_bar.
    n_cyl - 1 = 2 (v/c)^2 ln(R_max / r) on r_t <= r <= R_max bends a ray of impact parameter R by
        alpha(R) = 4 (v/c)^2 arccos(R / R_max)
    (line integral of the transverse gradient through the sphere r < R_max), which corresponds to
        4 G DeltaSigma = (2 v^2 / (pi R)) [arccos x + x / sqrt(1 - x^2)],   x = R / R_max,
    and to nothing beyond R_max.  The text multiplies this term by sin(I); the mean of sin(I)
    over random orientations is pi/4.  Two things are NOT in the manuscripts and are assumed here:
    that the index may be integrated as if spherical, and that every lens is a rotating disc.
    The divergence at R = R_max is the 'terminal shear ring' of the text (P#L1755).
    """
    g_bar = np.atleast_1d(np.asarray(inputs["g_bar_m_s2"], dtype=float))
    gm = ctx.constants["GM_sun"] * np.broadcast_to(np.asarray(inputs["baryonic_mass_msun"], dtype=float), g_bar.shape)
    a0 = yield_acceleration(ctx, inputs["redshift_lens"])
    radius = np.sqrt(gm / g_bar)
    v_squared = np.sqrt(a0 * gm)
    hubble_radius = ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"]
    r_max = np.sqrt(v_squared) * hubble_radius / ctx.constants["c"]
    r_t = np.sqrt(gm / a0)
    x = radius / r_max
    inside = (radius >= r_t) & (x < 1.0)
    safe = np.where(inside, x, 0.5)
    ring = np.arccos(safe) + safe / np.sqrt(1.0 - safe ** 2)
    anomalous = np.where(inside, (math.pi / 4.0) * (2.0 * v_squared / (math.pi * radius)) * ring, 0.0)
    return {"g_lens_m_s2": (4.0 / math.pi) * g_bar + anomalous}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """The isotropic index n_iso = (1 - 2 G M / (r c^2))^-1 (P#L1741-L1744) bends a ray of impact parameter b
    by Int grad_perp(n) dl = 4 G M / (b c^2), the general-relativistic value, for the same M that attracts
    matter in the Newtonian zone.  A dispersion-supported galaxy has no polarised shear (step 10, P#L1759),
    so no anomalous term enters: the ratio is 1."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
