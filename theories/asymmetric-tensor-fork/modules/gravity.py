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
(https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2262) without a rate: the fork takes the rate
of Einstein's equations (F2), borrowed from theories/status-quo.
"""
from pe_geodesics import StaticMetric
from pe_gravity import register
from pe_theory import borrow, observable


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


# Departure F2 (see modules/dynamics.py; restated in session 3 as four properties of the medium from which
# Lovelock's theorem gives Einstein's equations): the symmetric part obeys Einstein's equations, whose solution outside
# one static body is the areal line element above.  Outside a slowly rotating body the same equations give the
# Lense-Thirring field; that rate is borrowed from theories/status-quo (declared in the manifest), not derived here.
relativity = borrow("status-quo", "modules/gravity.py", only=[])

register(areal_metric, frame_dragging=relativity.frame_dragging)


@observable("gravity.inverse_square_deviation_range")
def inverse_square_deviation_range(inputs, ctx):
    """The weak field of the printed line element is 1/r at every separation far above 2GM/c^2, and the wave operator
    of the tensor has no mass term, so no Yukawa addition of any range.  The yield law F1 acts on the total field, which
    on a laboratory bench is the Earth's, eleven orders of magnitude above a0: its excess there is zero to every digit.
    No departure of any strength inside the scanned interval.  The same answer as Newton's and general relativity's."""
    return {"range_m": 0.0}
