"""The static field of one body in the Asymmetric Metric-Tensor model.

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

Settled by the author on 2026-12-16 (issue #127, after this extraction was made):
the areal line element is the canonical central-field metric, "the lapse is exact
to all orders in 2GM/(c^2 r)", r is the areal radius, and freely falling test
bodies follow timelike geodesics of the torsion-free Levi-Civita connection; the
isotropic matrix is "scoped strictly to homogeneous / locally uniform bulk strain,
not global central-field orbits".  He states the consequences gamma = beta = 1,
42.98"/century for Mercury and 1.751" at the solar limb.
https://github.com/lilalittle/asymmetric-tensor/issues/127#issuecomment-7762833305
(and the ledger theories/asymmetric-tensor/upstream/tom-fixes.tex L125-L130).

Before that comment the author drew no perihelion advance, no shadow size, no delay for a ray
passing a mass and no gyroscope precession from either form; he still prints no
shadow size, no ray delay and no gyroscope precession.  The numbers
returned for those are the exact geodesics of the printed metric, computed by
sdk/python/pe_geodesics.py: consequences worked out in this repository, declared
'stated: false' in the manifest (all but the perihelion advance, which the author
now states).  Nothing is stated about how the axis of a gyroscope is transported;
the geodetic answer assumes parallel transport, with the Levi-Civita connection the
author now names, along the geodesic and is declared 'postulated'.  Frame dragging is named
(https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2262) without a rate: the module abstains.
"""
from pe_geodesics import StaticMetric
from pe_gravity import register
from pe_theory import Abstain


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
    raise Abstain("the manuscripts name frame dragging as 'metric vorticity' in a list of roadmap items "
                  "(Preprint Sec. 16.1) and give no rate and no field of a rotating body")


register(areal_metric, frame_dragging=frame_dragging)
