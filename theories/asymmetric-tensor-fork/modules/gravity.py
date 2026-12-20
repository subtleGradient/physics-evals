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
the Lean library, was the row asymmetric-tensor-isotropic (deleted in turn 5
after the author retired that reading in #127); isotropic_metric is kept here.

The author draws no perihelion advance, no shadow size, no delay for a ray
passing a mass and no gyroscope precession from either form.  The numbers
returned for those are the exact geodesics of the printed metric, computed by
sdk/python/pe_geodesics.py: consequences worked out in this repository, declared
'stated: false' in the manifest.  Nothing is stated about how the axis of a
gyroscope is transported; the geodetic answer assumes parallel transport along
the geodesic in the Levi-Civita connection of the symmetric part, which is the connection the
manuscripts give it (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1785).
Frame dragging is named (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2262) without a rate.  Since 0.2 the rate is
worked out from the author's own field equation (below) instead of being borrowed.
"""
import math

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
    """Drift of a gyroscope on a circular polar orbit, mas per year, from the 0i component of the author's eq. 29.

    The printed symmetric part has a time-space component, S_0i = (1/alpha_s^2 - alpha_s^2) u_0 u_i =: w_i
    (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L167).
    Eq. 29 with eq. 32 (#L377, #L411) is, for a stationary source, laplacian(w_i) = 16 pi G rho v_i / c^3
    (derivations/FIELD_EQUATION.md, Result 2), so outside a rotating body w = 2 G (x cross J)/(c^3 r^3), and a
    gyroscope, transported in the connection of S, turns at -(c/2) curl w = (G/c^2 r^3) [3 (J.n) n - J].
    Averaged over a polar orbit that is G J/(2 c^2 r^3) along J; an axis in the orbital plane at declination
    delta turns out of the plane at that rate times cos(delta).  With J = M j the prefactor is GM j.
    This is Einstein's linear equation and Lense and Thirring's result: the author's eq. 29 is that equation.
    It is the model's own statement and the status quo's physics (same_physics_as in the manifest)."""
    c = ctx.constants["c"]
    rate = inputs["gm_m3_s2"] * inputs["spin_angular_momentum_per_mass_m2_s"] / (2 * c ** 2 * inputs["orbit_radius_m"] ** 3)
    return rate * math.cos(math.radians(inputs["gyro_declination_deg"])) / ARCSEC * 1e3 * JULIAN_YEAR_S


register(areal_metric, frame_dragging=frame_dragging)
