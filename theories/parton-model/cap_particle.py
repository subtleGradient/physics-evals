"""R = sigma(e+e- -> hadrons)/sigma_pt in the quark-parton model.

    R(s) = N_c * sum over quarks of Q_q^2 * beta_q (3 - beta_q^2) / 2

One-photon exchange to a pair of free point-like spin-1/2 quarks (PDG cross-section formulae, Eq. 51.2
integrated over angle).  u, d, s are massless; charm and bottom pairs appear above twice the lightest
open-flavour meson mass, with velocity beta.  No gluon radiation, no Z exchange, no resonances.
"""
import numpy as np


def register(T):

    @T.capability("ee.hadron_ratio")
    def hadron_ratio(ctx, sqrt_s):
        sqrt_s = np.asarray(sqrt_s, dtype=float)
        up, down = ctx.params["quark_charge_up"], ctx.params["quark_charge_down"]
        total = np.full_like(sqrt_s, up ** 2 + 2.0 * down ** 2)            # u, d, s
        for charge, name in ((up, "charm_threshold_mass_c2"), (down, "bottom_threshold_mass_c2")):
            beta = np.sqrt(np.clip(1.0 - (2.0 * ctx.params[name] / sqrt_s) ** 2, 0.0, 1.0))
            total = total + charge ** 2 * beta * (3.0 - beta ** 2) / 2.0
        return {"R": ctx.options["n_colors"] * total}
