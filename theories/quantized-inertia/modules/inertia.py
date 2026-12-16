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
"""
import math

import numpy as np
from pe_theory import Abstain, observable


def minimum_acceleration(ctx, redshift=0.0):
    """2 c^2 / Theta at the given redshift, m/s^2 (Eqs. 8 and 9)."""
    return 2.0 * ctx.constants["c"] ** 2 * (1.0 + redshift) / ctx.parameters["theta_m"]


def predicted(a_bar, a_min):
    """Eq. 8: the acceleration of a body orbiting visible matter whose Newtonian pull is a_bar."""
    a_bar = np.asarray(a_bar, dtype=float)
    return a_bar * np.sqrt(1.0 + a_min / a_bar)


@observable("galaxy.radial_acceleration")
def radial_acceleration(inputs, ctx):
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


NO_LIGHT = "out of scope: quantised inertia changes the inertia of matter; the papers on this machine give no law for the deflection of light"

for name in ("lensing.galaxy_acceleration", "lensing.mass_ratio"):
    def decline(inputs, ctx, reason=NO_LIGHT):
        raise Abstain(reason)
    observable(name)(decline)


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("out of scope: the author attributes the cosmic acceleration to the minimum acceleration 2 c^2 / Theta "
                  "(arXiv:1004.3303, abstract), not to a vacuum energy density; no such density is defined")
