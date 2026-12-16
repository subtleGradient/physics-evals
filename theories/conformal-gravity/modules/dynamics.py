"""Gravity that moves.  Conformal gravity is a metric theory with a universal coupling of matter, so gravitational
waves and light share one null cone, a self-gravitating body falls like a test body, G is a constant and there is
no preferred frame: those calculations are the status quo's, borrowed.  Radiation from binaries is a fourth-order
calculation the sources on this machine do not state; it is abstained.  The anomalous solar-system acceleration is
the theory's own: the Sun's linear term."""
from pe_theory import Abstain, borrow, observable

borrow("status-quo", "modules/dynamics.py", only=["gw.speed", "gw.potential_delay", "freefall.self_gravity", "gravity.constant_drift", "gravity.preferred_frame"])


@observable("orbit.anomalous_acceleration")
def anomalous_acceleration(inputs, ctx):
    """The Sun's own linear potential, N* gamma* c^2 r / 2, pulls inward by N* gamma* c^2 / 2 at every distance:
    2.4e-22 m/s^2 for one solar mass.  The global terms gamma_0 and kappa are centred on the Galaxy, not the Sun,
    and act on the Sun and the planets alike (their tide across Saturn's orbit is 1e-19 m/s^2)."""
    n_star = inputs["gm_m3_s2"] / ctx.constants["GM_sun"]
    return {"extra_acceleration_m_s2": n_star * ctx.parameters["gamma_star_per_m"] * ctx.constants["c"] ** 2 / 2.0}


@observable("binary.orbital_decay")
def orbital_decay(inputs, ctx):
    raise Abstain("gravitational radiation in a fourth-order theory: no calculation stated in the sources used")


@observable("binary.post_keplerian")
def post_keplerian(inputs, ctx):
    raise Abstain("the post-Keplerian set includes the orbital decay, which is not computed here")
