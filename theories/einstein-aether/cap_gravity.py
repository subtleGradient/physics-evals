"""Einstein-aether theory: what the published closed forms say, and nothing else.

The theory (Jacobson 2008, arXiv:0801.1547; Oost, Mukohyama & Wang 2018, arXiv:1802.04303,
Eqs. 2.3-2.5): general relativity plus a unit timelike vector field u with Lagrangian
    -[c1 g^ab g_mn + c2 d^a_m d^b_n + c3 d^a_n d^b_m - c4 u^a u^b g_mn] (D_a u^m)(D_b u^n).
Matter couples to the metric only (Jacobson Sec. 1.1: "I will therefore assume that matter
couples universally to the metric"; Oost after Eq. 2.5: "we assume that matter fields couple
only to g, so L_m is independent of u").

Included
  gravity.ppn           Jacobson Eqs. (2.2), (2.3) = Will 2014 Eqs. (43)-(47): gamma = beta = 1,
                        xi = alpha3 = 0, alpha1 and alpha2 exact functions of the c_i.  The
                        parameters refer to the measured Newton constant G_N = G/(1 - c14/2)
                        (Jacobson Eq. 2.1); every gravitational parameter mu the harness
                        supplies is G_N M, so the bare G of the action never appears.
  gw.propagation.lag    spin-2 waves: squared speed c^2/(1 - c13) relative to the aether rest
                        frame (Jacobson Eq. 4.1; Jacobson & Mattingly 2004 Table I), not
                        dispersive.  Light travels at c (matter couples to the metric only).
                        The observer's motion through the aether changes the one-way lag by
                        terms of order c13 v/c, which are dropped.
  relativity.*, gravity.free_fall.composition
                        matter couples to the metric only, so non-gravitational local physics
                        is special-relativistic and test bodies of any composition fall alike.
Through the harness's post-Newtonian adapters the first item also answers light deflection,
time delay, perihelion advance, redshift, gyroscope precession and the Nordtvedt effect.

Not included (declined or absent, because the sources give no closed form)
  gw.polarizations      five wave modes exist (two spin-2, two spin-1, one spin-0; Jacobson
                        Eqs. 4.4-4.6), and "in general the radiation includes" all three
                        (Jacobson Sec. 6), but the share of each in a binary's signal depends
                        on the bodies' "sensitivities", which "have not yet been computed"
                        (Jacobson Sec. 6.2).
  binary.post_keplerian the same sensitivities enter (Oost Eq. 3.9 and the text after it).
  gravity.static_metric no closed form at second order for general c_i in the sources
                        (Jacobson Sec. 7: a one-parameter family of static solutions).
  the spin-1 and spin-0 wave speeds (Jacobson Eqs. 4.2, 4.3): no capability asks for them.

Accuracy: the post-Newtonian parameters are exact in the c_i; the observables derived from
them are first post-Newtonian order (relative error of order mu/(r c^2)).
"""
import numpy as np

from pe.sdk import Declined


def preferred_frame_parameters(c1, c2, c13, c14):
    """Jacobson (2.2), (2.3):
        alpha1 = -8 (c3^2 + c1 c4) / (2 c1 - c1^2 + c3^2)
        alpha2 = alpha1/2 - (c1 + 2 c3 - c4)(2 c1 + 3 c2 + c3 + c4) / (c123 (2 - c14))
    rewritten with c3 = c13 - c1, c4 = c14 - c1 (identities, no approximation):
        c3^2 + c1 c4          = c1 c14 - 2 c1 c13 + c13^2
        2 c1 - c1^2 + c3^2    = 2 c1 (1 - c13) + c13^2
        c1 + 2 c3 - c4        = 2 c13 - c14
        2 c1 + 3 c2 + c3 + c4 = c13 + c14 + 3 c2          (the form Will's Eq. 47 uses)
        c123                  = c2 + c13
    so that nothing is lost when c13 and c14 are many orders of magnitude below c1."""
    alpha1 = -8.0 * (c1 * c14 - 2.0 * c1 * c13 + c13 * c13) / (2.0 * c1 * (1.0 - c13) + c13 * c13)
    alpha2 = 0.5 * alpha1 - (2.0 * c13 - c14) * (c13 + c14 + 3.0 * c2) / ((c2 + c13) * (2.0 - c14))
    return alpha1, alpha2


def register(T):

    @T.capability("gravity.ppn")
    def ppn(ctx):
        alpha1, alpha2 = preferred_frame_parameters(ctx.params["c1"], ctx.params["c2"],
                                                    ctx.params["c13"], ctx.params["c14"])
        return {"gamma": 1.0, "beta": 1.0, "alpha1": alpha1, "alpha2": alpha2, "alpha3": 0.0, "xi": 0.0}

    @T.capability("gw.propagation.lag")
    def gw_lag(ctx, f):
        # v_gw^2 = c^2 / (1 - c13)  =>  v_light / v_gw - 1 = sqrt(1 - c13) - 1, the same at every frequency
        lag = np.expm1(0.5 * np.log1p(-ctx.params["c13"]))
        return {"lag": np.full(np.shape(f), lag)}

    @T.capability("gw.polarizations")
    def gw_polarizations(ctx):
        raise Declined("spin-2, spin-1 and spin-0 waves are all radiated, but their shares depend on the bodies' "
                       "sensitivities, which the sources do not give in closed form")

    @T.capability("gravity.free_fall.composition")
    def free_fall_composition(ctx, Z1, N1, m1, Z2, N2, m2):
        return {"eotvos": np.zeros(np.shape(Z1))}

    @T.capability("relativity.light_speed_anisotropy")
    def light_speed_anisotropy(ctx, v):
        return {"anisotropy": np.zeros(np.shape(v))}

    @T.capability("relativity.time_dilation")
    def time_dilation(ctx, v):
        c = ctx.const["c"]
        beta = np.asarray(v, dtype=float) / c
        return {"deficit": -np.expm1(0.5 * np.log1p(-beta * beta))}

    @T.capability("relativity.vacuum_dispersion")
    def vacuum_dispersion(ctx, E):
        return {"delay_per_length": np.zeros(np.shape(E))}
