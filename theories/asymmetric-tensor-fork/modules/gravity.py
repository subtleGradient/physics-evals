"""The static field of one body: kept from the Asymmetric Metric-Tensor model as the extraction has it.

What the manuscripts state, and what this module takes from them:

  scalar admittance   alpha_s^2 = 1 - P_dyn/P_c with P_dyn = rho_tau GM/r and P_c = rho_tau c^2/2, that is
                      alpha_s^2 = 1 - 2GM/(r c^2), run by the author down to alpha_s = 0
                      (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L750-L754;
                      alpha_s(r) = (1 - r_c/r)^(1/2) at https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2738-L2740)
  line element        ds^2 = -alpha_s^2 c^2 dt^2 + alpha_s^-2 dr^2 + r^2 dOmega^2, printed in four of the
                      five documents:
                      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761 and #L4092-L4100,
                      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1165,
                      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1047-L1049
                      ("intrinsically anisotropic between radial motion ... and tangential motion"),
                      https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L652
  motion of bodies    "governed by the geodesic equation" of the metric (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L584)
  motion of light     "the null geodesic constraint" (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2152), bending as refraction
                      (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L978), "the standard gravitational deflection angle" and "the full
                      relativistic time delay and deflection angle" (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L104, #L141),
                      Shapiro delay from ds^2 = 0 (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2241)
  clocks              d tau = dt sqrt(1 - Delta P/P_c) = alpha_s dt (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L239-L240);
                      1 + z(r) = (1 - r_c/r)^(-1/2) (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2742-L2745)

Two inequivalent static metrics appear in the manuscripts.  This theory
implements the line element above, in which r is the areal radius; with
alpha_s^2 = 1 - 2GM/(r c^2) it is the Schwarzschild solution.  The other form,
the Cartesian matrix diag(-alpha_s^2, 1/alpha_s^2, 1/alpha_s^2, 1/alpha_s^2)
of the Preprint's Section 3.1 (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L181-L186, matrix at #L199-L204) and of
the Lean library, is theories/asymmetric-tensor-isotropic, which borrows
isotropic_metric from this file.

The author draws no perihelion advance, no shadow size, no delay for a ray
passing a mass and no gyroscope precession from either form.  The numbers
returned for those are the exact geodesics of the printed metric, computed by
sdk/python/pe_geodesics.py: consequences worked out in this repository, declared
'stated: false' in the manifest.  Nothing is stated about how the axis of a
gyroscope is transported; the geodetic answer assumes parallel transport along
the geodesic, which in the fork follows from F2.  Frame dragging is named
(https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2262) without a rate: the fork computes the rate
of Einstein's linearized equations (F2) at the end of this file; the number is general relativity's.
"""
import math

import numpy as np
from pe_geodesics import StaticMetric
from pe_gravity import ARCSEC, JULIAN_YEAR_S, register


def alpha_s_squared(gm, c):
    rs = 2 * gm / c ** 2
    return lambda r: 1 - rs / r


def areal_metric(gm, c):
    """ds^2 = -alpha_s^2 c^2 dt^2 + alpha_s^-2 dr^2 + r^2 dOmega^2, the line element the manuscripts print."""
    admittance = alpha_s_squared(gm, c)
    return StaticMetric(admittance, lambda r: 1 / admittance(r), lambda r: r * r, "asymmetric tensor, areal line element")


def isotropic_metric(gm, c):
    """diag(-alpha_s^2, 1/alpha_s^2, 1/alpha_s^2, 1/alpha_s^2) in Cartesian coordinates, r = |x| (Preprint Sec. 3.1, Lean)."""
    admittance = alpha_s_squared(gm, c)
    return StaticMetric(admittance, lambda r: 1 / admittance(r), lambda r: r * r / admittance(r), "asymmetric tensor, isotropic matrix")


def frame_dragging(inputs, ctx):
    """Turning of a gyroscope on a circular polar orbit round a slowly rotating body, mas per year.

    Departure F2 (modules/dynamics.py).  In weak fields the response of the symmetric part is the author's own linear
    equation (the Kroener incompatibility of the strain, P Sec. 4.3, which is the linearized Einstein tensor).  For a
    source of angular momentum J it has the time-space part of a rotating body, and a gyroscope at the place r n turns
    at (G / c^2 r^3) [3 (J.n) n - J] (Lense and Thirring 1918; Schiff 1960: general relativity's result, computed
    here and not borrowed).  On a polar orbit J.n = J sin(u); the part along J, averaged over the orbit, is the
    mean of 3 sin^2(u) - 1.  A gyroscope whose axis lies in the orbital plane at declination delta turns out of the
    plane at that rate times cos(delta)."""
    strength = inputs["gm_m3_s2"] * inputs["spin_angular_momentum_per_mass_m2_s"] / (ctx.constants["c"] ** 2 * inputs["orbit_radius_m"] ** 3)
    orbit_phase = np.linspace(0.0, 2.0 * math.pi, 720, endpoint=False)
    along_spin = np.mean(3.0 * np.sin(orbit_phase) ** 2 - 1.0)
    return strength * along_spin * math.cos(math.radians(inputs["gyro_declination_deg"])) / ARCSEC * 1e3 * JULIAN_YEAR_S


register(areal_metric, frame_dragging=frame_dragging)
