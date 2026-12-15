"""Total p p and pbar p cross-sections from two Regge poles (Donnachie and Landshoff 1992).

    sigma(s) = X (s/s0)^epsilon + Y (s/s0)^-eta,      s0 = (m_p c^2)^2

X, epsilon and eta are common to p p and pbar p (the Pomeron couples equally to particle and
antiparticle; the rho, omega, f, a trajectories are taken degenerate); Y differs.  The reference scale s0
is a convention absorbed by X and Y.  Five declared parameters, all fitted by the harness.  Nothing else
in the particle domain is answered.
"""
import numpy as np

from pe.sdk import Declined

PROTON, ANTIPROTON = 2212, -2212      # Particle Data Group Monte Carlo numbers (labels)


def register(T):

    @T.capability("hadron.total_cross_section")
    def total_cross_section(ctx, sqrt_s, projectile, target):
        if int(round(target)) != PROTON or int(round(projectile)) not in (PROTON, ANTIPROTON):
            raise Declined("only p p and pbar p are parametrised")
        y = ctx.params["reggeon_Y_pp"] if int(round(projectile)) == PROTON else ctx.params["reggeon_Y_pbarp"]
        s_ratio = (np.asarray(sqrt_s, dtype=float) / (ctx.const["m_p"] * ctx.const["c"] ** 2)) ** 2
        return {"sigma_tot": ctx.params["pomeron_X"] * s_ratio ** ctx.params["pomeron_epsilon"]
                             + y * s_ratio ** (-ctx.params["reggeon_eta"])}
