"""Galaxies in emergent gravity: rotation, the acceleration relation and lensing from the baryons alone.

Everything comes from Eq. 14 of Brouwer et al. 2021 (medium.py).  Two readings are needed that the
source does not supply, and one assumption that it states:

  * a disc is not spherical.  The eval gives the Newtonian speed V_bar(r) of the visible matter in the
    plane; it is read as the field of the sphere with G M_B(r) = V_bar^2 r.  This is the reading
    the formula's own domain (spherical symmetry) allows, and it is a choice;
  * where only g_bar is given (the binned relation) or only one radius (Tully-Fisher) the
    point-mass form g = g_bar + sqrt(a0 g_bar) is used, as Brouwer et al. do;
  * light: "we assumed that the gravitational potential of an ADM distribution produces the same
    lensing shear as an equivalent distribution of actual matter" (Sect. 2.4).

Outside the stated regime (g_bar > a0) the formula is still evaluated, and the theory reports the
whole apparent-dark-matter term as its own uncertainty there: the truth is then said to lie
between Newton and Eq. 14.  That width is a choice of this implementation; the source says only
that the prediction "should be taken with a grain of salt" there.
"""
import math

import numpy as np
from pe_theory import observable
from scipy.optimize import minimize_scalar

import medium

KILOMETRE = 1e3


def baryonic_speed_squared(inputs, stellar_scale=1.0):
    """Newtonian V^2 of the visible matter in (m/s)^2; SPARC writes an outward pull as a negative speed."""
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) * KILOMETRE for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    stars = inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    return gas * np.abs(gas) + stellar_scale * stars


def radii_m(inputs, ctx):
    return np.asarray(inputs["radius_kpc"], dtype=float) * KILOMETRE * ctx.constants["pc"]


def speeds(blocks, ctx, stellar_scale=1.0):
    """Circular speeds in km/s for a list of input blocks of one galaxy, and the Newtonian speeds.

    The blocks (for example the offered inner half and the asked outer half) are joined on one
    radial grid before the derivative of Eq. 14 is taken, and split again afterwards.
    """
    radius = np.concatenate([radii_m(block, ctx) for block in blocks])
    squared = np.concatenate([baryonic_speed_squared(block, stellar_scale) for block in blocks])
    order = np.argsort(radius, kind="stable")
    response = np.empty(radius.size)
    response[order] = medium.extended_response(radius[order], squared[order] * radius[order], ctx)
    floor = KILOMETRE ** 2                      # where the visible matter pulls outward: a token 1 km/s
    total = np.sqrt(np.maximum(squared + response * radius, floor)) / KILOMETRE
    newton = np.sqrt(np.maximum(squared, floor)) / KILOMETRE
    doubtful = medium.outside_regime(squared / radius, ctx)
    cuts = np.cumsum([len(block["radius_kpc"]) for block in blocks])[:-1]
    return [np.split(array, cuts) for array in (total, newton, doubtful)]


def own_uncertainty(total, newton, doubtful):
    return np.where(doubtful, total - newton, 0.0)


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    if not ctx.calibration:
        (total,), (newton,), (doubtful,) = speeds([inputs], ctx)
        return {"v_circ_kms": total}, {"sigma": {"v_circ_kms": own_uncertainty(total, newton, doubtful)}}
    # Part of the curve is offered.  The medium has no number per galaxy, but the stars do: one common
    # scale of the stellar mass-to-light ratios, within the scatter of population models.
    calibration = ctx.calibration
    target = np.asarray(calibration["targets"]["v_circ_kms"], dtype=float)
    error = np.asarray(calibration["sigma"]["v_circ_kms"], dtype=float)
    width = ctx.parameters["upsilon_scatter_dex"]
    blocks = [calibration["inputs"], inputs]

    def cost(log_scale):
        model = speeds(blocks, ctx, 10.0 ** log_scale)[0][0]
        return float(np.sum(((model - target) / error) ** 2) + (log_scale / width) ** 2)

    best = minimize_scalar(cost, bounds=(-5.0 * width, 5.0 * width), method="bounded", options={"xatol": 1e-6})
    total, newton, doubtful = (part[1] for part in speeds(blocks, ctx, 10.0 ** best.x))
    return {"v_circ_kms": total}, {"sigma": {"v_circ_kms": own_uncertainty(total, newton, doubtful)}, "fitted": 1}


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    """Point-mass form, Eq. 17: g = g_bar + sqrt(a0 g_bar).  The dependence on the slope of the mass
    profile (Eq. 14) cannot be evaluated from g_bar alone."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    response = medium.point_mass_response(g_bar, ctx)
    return {"g_obs_m_s2": g_bar + response}, {"sigma": {"g_obs_m_s2": np.where(medium.outside_regime(g_bar, ctx), response, 0.0)}}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    """Eq. 16 at the outermost measured radius, all visible matter taken as enclosed:
    V^2 = V_bar^2 + sqrt(a0 V_bar^2 r).  The curve of a point mass is not flat in this theory; it falls
    slowly towards (a0 G M)^(1/4), and the speed asked for is read as the speed at that radius."""
    radius = inputs["radius_outer_kpc"] * KILOMETRE * ctx.constants["pc"]
    squared = (inputs["v_baryon_outer_kms"] * KILOMETRE) ** 2
    g_bar = squared / radius
    response = float(medium.point_mass_response(g_bar, ctx))
    total = math.sqrt(squared + response * radius) / KILOMETRE
    doubt = total - math.sqrt(squared) / KILOMETRE if g_bar > medium.acceleration_scale(ctx) else 0.0
    return {"v_flat_kms": total}, {"sigma": {"v_flat_kms": doubt}}


@observable("lensing.galaxy_acceleration")
def lensing_acceleration(inputs, ctx):
    """A point mass M_B and its apparent dark matter M_D(r) = sqrt(c H0 M_B / 6 G) r (Eq. 15), lensing
    as the same distribution of real matter would.  M_D grows as r: a singular isothermal sphere, for
    which 4 G DeltaSigma(R) is the acceleration at R, sqrt(a0 g_bar).  For the point mass the excess
    surface density is M / (pi R^2), so its part is (4 / pi) g_bar."""
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    return {"g_lens_m_s2": (4.0 / math.pi) * g_bar + medium.point_mass_response(g_bar, ctx)}


@observable("lensing.mass_ratio")
def lensing_mass_ratio(inputs, ctx):
    """Apparent dark matter bends light as the same amount of real matter would (the assumption of
    Brouwer et al., Sect. 2.4), so the mass that bends light is the mass that holds the stars."""
    return {"lensing_to_dynamical_mass_ratio": np.ones(len(inputs["sigma_star_kms"]))}
