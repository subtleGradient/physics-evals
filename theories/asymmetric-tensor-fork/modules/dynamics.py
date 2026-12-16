"""Gravity that moves, in the fork.

Kept from the manuscripts: one wave operator and one speed c for the symmetric (gravitational) and the
antisymmetric (electromagnetic) part of the tensor,
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844

Departure F2, restated in session 3 as four properties of the medium (README.md, "F2 as four properties").
The manuscripts give the field of one static body and, in weak fields, the Kroener incompatibility of the strain,
which is the linearized Einstein tensor (P Sec. 4.3); they give no equation for a strong field that changes.  The fork
postulates that the response of the symmetric part (L1) is sourced by the stress of defects and waves, (L2) contains
the symmetric part and nothing else of the medium (not its rest frame u_mu,
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L172,
and not a separate scalar), (L3) is of second order, (L4) conserves stress.  By Lovelock's theorem (1971) such
equations are Einstein's, and the author's printed static line element is already their solution outside one body.
Everything that follows is general relativity's and is BORROWED from theories/status-quo, not derived here and
not typed again: the quadrupole formula, the post-Keplerian relations, no Nordtvedt effect, a constant G, no
preferred frame.  (In session 3 I first replaced several of these borrows by the same results computed in this
file; the reviewer pointed out that typing a published result again moves a number and removes nothing, and the
borrows were restored.  LEDGER.md, finding P2.)

Own statements: the speed of gravitational waves and their delay in a potential, which are readings of the author's
K1 (one wave operator for both parts of the tensor), and the extra acceleration of the smooth yield law F1.
"""
from pe_theory import borrow, observable

import medium

borrow("status-quo", "modules/dynamics.py", exclude=["gw.speed", "gw.potential_delay", "orbit.anomalous_acceleration"])


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """Kept: "longitudinal volumetric strain (gravity) and transverse rotational strain (electromagnetism)
    are forced to propagate at the identical acoustic phase limit of the continuum (c)", P#L839-L844.
    Under F2 the radiating modes are the two transverse ones; their speed is the same c."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """F1 in the solar system, the part that is the same in every direction: g - g_N = g_N / (exp(sqrt(g_N / a0)) - 1),
    which is below 1e-300 m/s^2 for every planet.  (The part that is not the same in every direction, the quadrupole
    induced by the Galaxy's field, is in modules/near_field.py and is not small.)  (The original answered zero because its switch is abrupt.)  Unlike the status quo the
    fork has no cosmological-constant term here: its expansion law (K5) is not Lambda-CDM's."""
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    return {"extra_acceleration_m_s2": float(medium.excess(newtonian, medium.yield_acceleration(ctx)))}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """Kept (K1): the symmetric and the antisymmetric part obey one wave operator, https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844.
    In the admittance of K2 a wave of either part has the radial speed c alpha_s^2, so both are held back by the same
    time on the same path, whatever the potential.  The same answer as general relativity's."""
    return {"gw_minus_light_delay_s": 0.0}


@observable("gravity.graviton_mass")
def graviton_mass(inputs, ctx):
    """Kept (K1): the one wave operator of both parts of the tensor is d'Alembert's, with no mass term
    (https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844), so gravitational waves of all
    frequencies travel at c.  (The fourth-order term with the core radius that the Preprint adds near a defect is not
    a mass term and is not used in the fork: property L3 of F2.)  The same answer as general relativity's."""
    return {"graviton_mass_ev": 0.0}
