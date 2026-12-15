"""What the manuscripts state about gravity that moves: wave speed, and the field near a mass.

Each function implements one statement and cites it.  Where the manuscripts are silent the
function abstains with the reason.  Nothing here is derived beyond the cited lines.
Permalink base (P): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex
Cheat Sheet (C):    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex
"""
import math

from pe_theory import observable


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
