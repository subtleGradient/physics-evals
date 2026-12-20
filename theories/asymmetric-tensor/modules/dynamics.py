"""What the manuscripts state about gravity that moves: wave speed, and the field near a mass.

Each function implements one statement and cites it.  Where the manuscripts are silent the
function abstains with the reason.  Nothing here is derived beyond the cited lines.
Permalink base (P): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex
Cheat Sheet (C):    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex
"""
import math

from pe_theory import Abstain, observable


def yield_acceleration(ctx):
    """a0 = c^2 / (2 pi R_h0), m/s^2.  P#L1670-L1677 (the same statement the galactic module implements)."""
    return ctx.constants["c"] ** 2 / (2.0 * math.pi * ctx.parameters["R_h0_mpc"] * 1e6 * ctx.constants["pc"])


@observable("gw.speed")
def gw_speed(inputs, ctx):
    """"Because both the symmetric diagonals and antisymmetric off-diagonals are bounded by the
    identical geometric wave operator, longitudinal volumetric strain (gravity) and transverse
    rotational strain (electromagnetism) are forced to propagate at the identical acoustic phase
    limit of the continuum (c)."  P#L839-L844
    The stated vacuum equation is d'Alembert's, so the statement holds at every frequency."""
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.potential_delay")
def potential_delay(inputs, ctx):
    """For light the manuscripts give a refractive index in a potential, n_iso = (1 - 2GM/(r c^2))^-1, and
    around a rotating galaxy a second, 'cylindrical' index n_cyl = (1 - 2 (v_rot/c)^2 ln(R_max/r))^-1 out
    to R_max = v_rot/H0 (P#L1736-L1755, implemented by the galactic module).  For gravitational waves
    they give the source-free wave equation with the speed c (P#L839-L844) and nothing about
    propagation through a potential: whether the longitudinal wave shares either index is not stated."""
    raise Abstain("the manuscripts give light a refractive index in a gravitational potential and say nothing about "
                  "gravitational waves crossing one")


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """Where the Newtonian acceleration exceeds the yield acceleration a0 the manuscripts state
    plain Newtonian motion: "When this applied gravitational stress exceeds the yield threshold
    (g > a0), the coordinate layers slip.  The velocity profile evaluates via Keplerian limits"
    C#L1356-L1362; "a free rotational state structured by Newtonian gravity (1/r^2)" P#L1681-L1682.
    The switch is abrupt in the text (no interpolating function), so nothing is added above a0.
    Below a0 the text gives v^4 = a0 G M (P#L1711-L1716), i.e. a pull sqrt(a0 g_N) in place of g_N."""
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    a0 = yield_acceleration(ctx)
    extra = 0.0 if newtonian > a0 else math.sqrt(a0 * newtonian) - newtonian
    return {"extra_acceleration_m_s2": extra}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """"Dynamic fluctuations in this compressive field propagate as Gravitational Radiation." C#L3444-L3449
    That sentence and the source-free wave equation (P#L839-L844) are all the manuscripts say about
    radiation.  The one sourced equation, box S = (8 pi G / Lambda c^4) box T (P#L825-L830), is the
    d'Alembertian of an algebraic relation between strain and stress and gives no field outside
    matter; the 1/r potential comes from a separately assumed Laplace equation (P#L815).  No energy
    flux, no coupling of the wave to a moving source and no two-body equation of motion is stated.
    2026-12-16: the author withdrew the longitudinal wave and moved radiation to the transverse-traceless
    shear h_ij^TT, adding that "deriving the full spin-2 quadrupole wave equation dynamically from one closed
    continuum PDE ... is still an open problem tied directly to #129":
    https://github.com/lilalittle/asymmetric-tensor/issues/132#issuecomment-7763280464"""
    raise Abstain("todo: a sourced wave equation for the transverse-traceless shear h_ij^TT, to which the author moved gravitational "
                  "radiation on 2026-12-16 (#132), with its energy flux; he states that this spin-2 wave equation is still open (#129)")


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    """The manuscripts state a static metric around one body and geodesic motion in it (P#L584); the
    gravity pack draws the consequences for test bodies.  Two comparable masses, the clock of a
    moving self-gravitating body, and light passing a moving companion are not treated."""
    raise Abstain("the manuscripts give the field of one static body; they state no two-body equations of motion, "
                  "so periastron advance, clock term and propagation delay of a binary do not follow from them")


@observable("freefall.self_gravity")
def self_gravity(inputs, ctx):
    """"inertial density cancels with gravitational density ... acceleration due to gravity applies
    independently of internal mass or boundary velocity" C#L2662; "the Weak Equivalence Principle
    mandates that inertial mass and passive gravitational mass are identical" P#L558.  Both are
    statements of the weak principle.  Whether the energy of a body's own gravitational field has the
    same weight as inertia is a further statement, which the manuscripts do not make."""
    raise Abstain("the manuscripts assert the weak equivalence principle; they do not say whether gravitational self-energy weighs what it resists")


@observable("gravity.constant_drift")
def constant_drift(inputs, ctx):
    """The manuscripts let the yield acceleration depend on epoch, a0(z) = c^2 / (2 pi R_h0 (1 + z))
    (P#L1670-L1677); G appears throughout as a constant and no statement about its time dependence is made."""
    raise Abstain("the manuscripts use G as a constant and make no statement about its variation in time")


@observable("gravity.preferred_frame")
def preferred_frame(inputs, ctx):
    """The continuum has a state of rest: "u_mu: Continuum 4-Velocity.  The normalized, timelike vector
    field (u_mu u^mu = -1) representing the rest frame of the coordinate metric" P#L172.  For light the
    manuscripts assert that motion through it is undetectable (P#L2240, a roadmap entry).  For the
    gravitational field of a body moving through the continuum they state nothing, and the PPN
    coefficients are defined by exactly that."""
    raise Abstain("the manuscripts introduce a rest frame of the continuum (a unit timelike vector field) but do not state "
                  "the field of a body moving through it; alpha_1, alpha_2 and xi cannot be read off")
