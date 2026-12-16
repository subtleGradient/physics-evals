"""Quantised inertia (McCulloch), as printed in arXiv:1709.04918.

Postulate (Eq. 1 of the paper): a body of gravitational mass m and acceleration a relative to the
surrounding matter has the inertial mass

    m_i = m (1 - 2 c^2 / (|a| Theta)) ,

with Theta the diameter of the observable universe.  Gravity is Newton's.

Chain to the prediction (Eqs. 3 to 8 of the paper, pp. 3-4).  For a star in a circular orbit around
visible matter whose Newtonian pull is a_bar = G M / r^2:

    m_i a = G M m / r^2                          (3)
    (1 - 2 c^2 / (|a| Theta)) a = a_bar          (4)

The paper then splits the acceleration into the orbital part a and a residual part a' "due to
inhomogeneities in the matter distribution", and assumes that a' equals the minimum acceleration
2 c^2 / Theta that the postulate allows.  With that assumption (it is an additional one; Eq. 4 alone
gives a = a_bar + 2 c^2 / Theta) the terms cancel to

    a^2 = a_bar (a + a')  ->  a^2 = a_bar^2 + a_bar 2 c^2 / Theta          (6, 7)
    a = a_bar sqrt(1 + 2 c^2 / (a_bar Theta))                              (8)

which is what the author compares with the SPARC galaxies and what this module computes.  (Eq. 7
replaces the a on the right of Eq. 6 by a_bar; the module follows the printed Eq. 8.)  At the edge
of a galaxy Eq. 8 tends to v^4 = 2 G M c^2 / Theta (Eq. 11).  At redshift z the paper takes
Theta = Theta_now / (1 + z) (Eq. 9).

Nothing is fitted.  Theta is the number printed on p. 4 of the paper, read from the manifest.

Light.  The theory as published has no law for light: gravity is unchanged and a photon is not a
slowly accelerated body.  It therefore has no answer to a lensing measurement.  Two of the galaxy
observables are also asked by lensing evals (the same names, larger radii, smaller accelerations);
the module recognizes those questions by their inputs and declines them (the lead's ruling,
2026-12-15).  The test: rotation curves end near 100 kpc and near 2e-12 m/s^2 (the largest radius
and the smallest binned acceleration of the SPARC dev data are 108 kpc and 2.0e-12 m/s^2), so a
question about a radius beyond BEYOND_ROTATION_CURVES_KPC or an acceleration below
BELOW_ROTATION_CURVES_M_S2 can only have been measured with light.
"""
import math

import numpy as np
from pe_theory import Abstain, observable


NO_LIGHT = "out of scope: the theory as published has no law for light"
BEYOND_ROTATION_CURVES_KPC = 120.0
BELOW_ROTATION_CURVES_M_S2 = 1e-12


def minimum_acceleration(ctx, redshift=0.0):
    """2 c^2 / Theta at the given redshift, m/s^2 (Eqs. 8 and 9)."""
    return 2.0 * ctx.constants["c"] ** 2 * (1.0 + redshift) / ctx.parameters["theta_m"]


def predicted(a_bar, a_min):
    """Eq. 8: the acceleration of a body orbiting visible matter whose Newtonian pull is a_bar."""
    a_bar = np.asarray(a_bar, dtype=float)
    return a_bar * np.sqrt(1.0 + a_min / a_bar)


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
    if np.min(np.asarray(inputs["g_bar_m_s2"], dtype=float)) < BELOW_ROTATION_CURVES_M_S2:
        raise Abstain(NO_LIGHT + "; accelerations this small are measured by lensing, not by rotation curves")
    return {"g_obs_m_s2": predicted(inputs["g_bar_m_s2"], minimum_acceleration(ctx))}


@observable("galaxy.rotation_curve")
def rotation_curve(inputs, ctx):
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * 1e3 * ctx.constants["pc"]
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    squared = gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    squared = np.maximum(squared, 1.0) * 1e6           # (m/s)^2; a token 1 km/s where the visible matter pulls outward
    a = predicted(squared / radius, minimum_acceleration(ctx))
    return {"v_circ_kms": np.sqrt(a * radius) / 1e3}


@observable("galaxy.tully_fisher")
def tully_fisher(inputs, ctx):
    if inputs["radius_outer_kpc"] > BEYOND_ROTATION_CURVES_KPC:
        raise Abstain(NO_LIGHT + "; a circular speed at this radius is measured by lensing, not by a rotation curve")
    radius = inputs["radius_outer_kpc"] * 1e3 * ctx.constants["pc"]
    a_bar = (inputs["v_baryon_outer_kms"] * 1e3) ** 2 / radius
    a = float(predicted(a_bar, minimum_acceleration(ctx, inputs.get("redshift", 0.0))))
    return {"v_flat_kms": math.sqrt(a * radius) / 1e3}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Eq. 8 for a planet: a - a_bar, written without cancellation.  Tends to c^2 / Theta."""
    a_bar = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    a_min = minimum_acceleration(ctx)
    return {"extra_acceleration_m_s2": a_min / (1.0 + math.sqrt(1.0 + a_min / a_bar))}


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    """The factor m_i / m of Eq. 1 depends on the acceleration alone: two bodies falling together have the same."""
    return {"eotvos_parameter": 0.0}


for name in ("lensing.galaxy_acceleration", "lensing.mass_ratio"):
    def decline(inputs, ctx, reason=NO_LIGHT):
        raise Abstain(reason)
    observable(name)(decline)


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("out of scope: the author attributes the cosmic acceleration to the minimum acceleration 2 c^2 / Theta "
                  "(arXiv:1004.3303, abstract), not to a vacuum energy density; no such density is defined")
