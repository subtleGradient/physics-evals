"""Waves in the medium and compact binaries."""
import math

import numpy as np

from pe.sdk import Declined

import medium


def register(T):

    @T.capability("gw.propagation.lag")
    def lag(ctx, f):
        if medium.law(ctx) == "river":
            # The river's only field equation is Poisson's, which is elliptic: nothing propagates.
            raise Declined("river law: gravity is instantaneous, there are no waves")
        # elastic, capillary: a transverse-traceless ripple e_ij of the strain has kinetic energy
        # (d_t e)^2 / 4c^2 and incompatibility energy (grad e)^2 / 4, whatever its frequency:
        # it travels at c exactly.  The gradient energy of N does not involve e_ij.
        return {"lag": 0.0 * np.asarray(f, dtype=float)}

    @T.capability("gw.polarizations")
    def polarizations(ctx):
        if medium.law(ctx) == "river":
            raise Declined("river law: no radiation")
        # elastic: the momentum constraint removes the longitudinal parts of the strain and the
        # integration-constant component is pressureless, so it carries no wave of its own:
        # two transverse-traceless modes.  capillary: the same tensor sector; the mode of N is
        # assumed not to be radiated by binaries at accelerations far above a0 (README, open item 4).
        if medium.law(ctx) == "capillary":
            ctx.assume("binaries at accelerations far above a0 do not radiate the N mode; not derived here")
        return {"tensor": 1.0, "vector": 0.0, "scalar": 0.0}

    @T.capability("binary.post_keplerian")
    def post_keplerian(ctx, Pb, e, x, mu1, mu2):
        """Two point masses.  elastic and capillary reduce to Einstein's equations here, so these
        are that theory's standard results, quoted at the same truncation as theories/standard
        uses (Damour and Deruelle 1986; second-order periastron advance, Damour and Schaefer
        1988; quadrupole formula, Peters 1964).  river: the conservative terms are taken over
        from the one-body solution with the total mass at first order, which is not a derivation
        for comparable masses; what the law does say is that there is no radiation."""
        if medium.law(ctx) == "river":
            ctx.assume("conservative two-body terms taken over from the one-body solution with the total mass")
        else:
            ctx.assume("post-Keplerian formulas quoted from the Einstein equations this law reduces to"
                       + ("; no radiation of the N mode" if medium.law(ctx) == "capillary" else ""))
        c = ctx.const["c"]
        mu1, mu2 = np.asarray(mu1, dtype=float), np.asarray(mu2, dtype=float)
        n = 2.0 * math.pi / Pb
        total = mu1 + mu2
        beta2 = (total * n) ** (2.0 / 3.0) / (c * c)          # (orbital speed / c)^2
        beta = np.sqrt(beta2)
        one = 1.0 - e * e
        x1, x2 = mu1 / total, mu2 / total
        if medium.law(ctx) == "river":
            decay = 0.0 * beta
            second_order, mass_function = 0.0, 0.0
        else:
            second_order = beta2 * ((39.0 / 4.0 * x1 ** 2 + 27.0 / 4.0 * x2 ** 2 + 15.0 * x1 * x2) / one
                                    - (13.0 / 4.0 * x1 ** 2 + 1.0 / 4.0 * x2 ** 2 + 13.0 / 3.0 * x1 * x2))
            mass_function = beta2 * (3.0 - x1 * x2 / 3.0)
            decay = (-192.0 * math.pi / 5.0 * beta ** 5 * mu1 * mu2 / total ** 2
                     * (1.0 + 73.0 / 24.0 * e ** 2 + 37.0 / 96.0 * e ** 4) / one ** 3.5)
        return {
            "omega_dot": 3.0 * n * beta2 / one * (1.0 + second_order),
            "gamma": e / n * beta2 * mu2 * (mu1 + 2.0 * mu2) / total ** 2,
            "pb_dot": decay,
            "shapiro_r": mu2 / c ** 3,
            "shapiro_s": x * n * total / (mu2 * beta) * (1.0 + mass_function),
            "delta_theta": beta2 * (3.5 * mu1 ** 2 + 6.0 * mu1 * mu2 + 2.0 * mu2 ** 2) / total ** 2,
            "spin_precession_1": n * beta2 / one * mu2 * (4.0 * mu1 + 3.0 * mu2) / (2.0 * total ** 2),
            "spin_precession_2": n * beta2 / one * mu1 * (4.0 * mu2 + 3.0 * mu1) / (2.0 * total ** 2),
        }
