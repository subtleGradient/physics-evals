"""What the manuscripts state about gravity that moves: wave speed, and the field near a mass.

Fork of theories/asymmetric-tensor/modules/dynamics.py.  Two functions differ and say so (FORK):
gw.potential_delay answers zero instead of abstaining, orbit.anomalous_acceleration uses the
smooth galactic law.  The rest is the original: each function implements one statement and
cites it, and abstains where the manuscripts are silent.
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
    """FORK.  The original abstains: the manuscripts give light a refractive index in a potential
    (n_iso, and around a rotating galaxy the cylindrical n_cyl, P#L1736-L1755) and give gravitational
    waves a vacuum speed with no index.  The fork's galactic module uses ONE index for light, that of
    the potential of the pull that moves matter, and its gravitational wave is the transverse-traceless
    wave of the symmetric sector (modules/lorentz.py), whose static limit is the metric light moves in.
    Both then cross a potential on the null rays of the same metric and are delayed alike, whatever the
    delay: the difference is zero.  A reading the manuscripts do not print (stated: false)."""
    return {"gw_minus_light_delay_s": 0.0}


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """FORK.  The original adds nothing above a0 (the switch is abrupt in the text, C#L1356-L1362,
    P#L1681-L1682) and sqrt(a0 g_N) - g_N below it.  The fork's galactic law g^4 = g_N^2 (g^2 + a0^2)
    (modules/galaxies.py) is used here too, so that one law serves the planets and the galaxies:
    the extra pull is g_N (nu - 1), which for g_N >> a0 is a0^2 / (2 g_N), about 1e-18 m/s^2 at the
    Earth and 1e-16 at Neptune, far below the planetary bounds."""
    newtonian = inputs["gm_m3_s2"] / inputs["orbit_radius_m"] ** 2
    y = newtonian / yield_acceleration(ctx)
    # nu - 1 without cancellation: with s = sqrt(1 + 4/y^2) - 1 = (4/y^2) / (sqrt(1 + 4/y^2) + 1),
    # nu^2 = 1 + s/2 and nu - 1 = (s/2) / (nu + 1).
    s = (4.0 / (y * y)) / (math.sqrt(1.0 + 4.0 / (y * y)) + 1.0)
    nu = math.sqrt(1.0 + s / 2.0)
    return {"extra_acceleration_m_s2": newtonian * (s / 2.0) / (nu + 1.0)}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    """"Dynamic fluctuations in this compressive field propagate as Gravitational Radiation." C#L3444-L3449
    That sentence and the source-free wave equation (P#L839-L844) are all the manuscripts say about
    radiation.  The one sourced equation, box S = (8 pi G / Lambda c^4) box T (P#L825-L830), is the
    d'Alembertian of an algebraic relation between strain and stress and gives no field outside
    matter; the 1/r potential comes from a separately assumed Laplace equation (P#L815).  No energy
    flux, no coupling of the wave to a moving source and no two-body equation of motion is stated."""
    raise Abstain("the manuscripts state that fluctuations of the compressive field propagate as gravitational radiation, "
                  "but give no sourced wave equation, no energy flux and no two-body dynamics from which a rate could follow")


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
