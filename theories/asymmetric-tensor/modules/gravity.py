"""The static field of one body in the Asymmetric Metric-Tensor model.

What the manuscripts state, and what this module takes from them:

  scalar admittance   alpha_s^2 = 1 - P_dyn/P_c with P_dyn = rho_tau GM/r and P_c = rho_tau c^2/2, that is
                      alpha_s^2 = 1 - 2GM/(r c^2), run by the author down to alpha_s = 0
                      (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L750-L754)
  symmetric sector    U_00 = -alpha_s^2 and U_11 = U_22 = U_33 = 1/alpha_s^2 in Cartesian coordinates:
                      "A single scalar constant occupies all three spatial directions simultaneously"
                      (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L181-L186, matrix at #L199-L204)
  motion of bodies    "governed by the geodesic equation" of that metric (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L584)
  motion of light     "the null geodesic constraint of the asymmetric metric" (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2152), bending as
                      refraction (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L978), Shapiro delay from ds^2 = 0 (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2241)
  clocks              d tau = dt sqrt(1 - Delta P/P_c) = alpha_s dt (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L239-L240);
                      1 + z = alpha_observer/alpha_emitter (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2143-L2146)

The manuscripts draw no post-Newtonian consequence from these statements.  The
numbers returned here are the exact geodesics of the stated metric, computed by
sdk/python/pe_geodesics.py; they are consequences, not quotations.

Two inequivalent static metrics appear in the author's manuscripts.  This
theory implements the isotropic one above, which is the one in the Preprint
and in the Lean library.  The areal form of the Cheat Sheet is
theories/asymmetric-tensor-areal, which borrows areal_metric from this file.

Not stated anywhere: how the axis of a gyroscope is transported.  The geodetic
answer assumes parallel transport along the geodesic and is declared
'postulated'.  Frame dragging is named (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2262) without a rate:
the module abstains.
"""
from pe_geodesics import StaticMetric
from pe_gravity import register
from pe_theory import Abstain


def alpha_s_squared(gm, c):
    rs = 2 * gm / c ** 2
    return lambda r: 1 - rs / r


def isotropic_metric(gm, c):
    """diag(-alpha_s^2, 1/alpha_s^2, 1/alpha_s^2, 1/alpha_s^2) in Cartesian coordinates, r = |x|."""
    admittance = alpha_s_squared(gm, c)
    return StaticMetric(admittance, lambda r: 1 / admittance(r), lambda r: r * r / admittance(r), "asymmetric tensor, isotropic form")


def areal_metric(gm, c):
    """diag(-alpha_s^2, alpha_s^-2, r^2, r^2 sin^2 theta), the Cheat Sheet's 'Rosetta' form (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761, #L4092-L4099)."""
    admittance = alpha_s_squared(gm, c)
    return StaticMetric(admittance, lambda r: 1 / admittance(r), lambda r: r * r, "asymmetric tensor, areal form")


def frame_dragging(inputs, ctx):
    raise Abstain("the manuscripts name frame dragging as 'metric vorticity' in a list of roadmap items "
                  "(Preprint Sec. 16.1) and give no rate and no field of a rotating body")


register(isotropic_metric, frame_dragging=frame_dragging)
