"""General relativity in the strong-field and radiative regime.

What is implemented, and to what accuracy:

gw.propagation.lag      exact: gravitational waves follow null geodesics, lag = 0 at all frequencies.
gw.polarizations        exact: two tensor (helicity +-2) modes only.
binary.post_keplerian   Damour-Deruelle / Damour-Taylor post-Keplerian parameters for two point masses:
                          omega_dot   first + second post-Newtonian order (Damour & Schaefer 1988)
                          gamma       leading order
                          pb_dot      quadrupole formula (Peters 1964), 2.5PN; the 3.5PN correction
                                      (relative size 1.4e-5 for the double pulsar, a fifth of its
                                      measurement error) is NOT included
                          shapiro_r   leading order; shapiro_s from the mass function with its 1PN term
                          delta_theta leading order
                          spin_precession_1, _2   geodetic precession, leading order (Barker & O'Connell 1975)
                        Not included: spin-orbit (Lense-Thirring) contributions to omega_dot, finite-size
                        effects, next-to-leading-order signal propagation.  Evals remove the spin
                        contribution, as the capability says.  Accuracy: a few 1e-6 relative in omega_dot
                        (third post-Newtonian order), about 1e-5 in the others.
gravity.shadow.diameter Schwarzschild: 2 sqrt(27) G M / c^2 = 10.39.  Kerr shadows have mean diameters
                        between 9.6 and 10.4 G M / c^2 depending on spin and inclination; not modelled.
"""
import math

import numpy as np


def register(T):

    @T.capability("gw.propagation.lag")
    def gw_lag(ctx, f):
        return {"lag": np.zeros_like(np.asarray(f, dtype=float))}

    @T.capability("gw.polarizations")
    def gw_polarizations(ctx):
        return {"tensor": 1.0, "vector": 0.0, "scalar": 0.0}

    @T.capability("binary.post_keplerian")
    def post_keplerian(ctx, Pb, e, x, mu1, mu2):
        c = ctx.const["c"]
        mu1 = np.asarray(mu1, dtype=float)
        mu2 = np.asarray(mu2, dtype=float)
        mu = mu1 + mu2
        X1, X2 = mu1 / mu, mu2 / mu
        n = 2.0 * math.pi / Pb
        beta2 = np.cbrt(mu * n) ** 2 / (c * c)          # (orbital velocity / c)^2
        q = 1.0 - e * e
        # periastron advance per orbit, k = k_1PN (1 + f_O beta^2); e is the time eccentricity of body 1
        f_O = (39.0 / 4.0 * X1 ** 2 + 27.0 / 4.0 * X2 ** 2 + 15.0 * X1 * X2) / q \
            - (13.0 / 4.0 * X1 ** 2 + 1.0 / 4.0 * X2 ** 2 + 13.0 / 3.0 * X1 * X2)
        k = 3.0 * beta2 / q * (1.0 + f_O * beta2)
        # quadrupole radiation damping
        enhancement = (1.0 + 73.0 / 24.0 * e ** 2 + 37.0 / 96.0 * e ** 4) / q ** 3.5
        pb_dot = -192.0 * math.pi / 5.0 * beta2 ** 2.5 * X1 * X2 * enhancement
        geodetic = n * beta2 / q / 2.0
        return {
            "omega_dot": n * k,
            "gamma": e / n * X2 * (1.0 + X2) * beta2,
            "pb_dot": pb_dot,
            "shapiro_r": mu2 / c ** 3,
            "shapiro_s": n * x / (np.sqrt(beta2) * X2) * (1.0 + (3.0 - X1 * X2 / 3.0) * beta2),
            "delta_theta": beta2 * (3.5 * X1 ** 2 + 6.0 * X1 * X2 + 2.0 * X2 ** 2),
            "spin_precession_1": geodetic * X2 * (4.0 * X1 + 3.0 * X2),
            "spin_precession_2": geodetic * X1 * (4.0 * X2 + 3.0 * X1),
        }

    @T.capability("gravity.shadow.diameter")
    def shadow(ctx, mu):
        # photon sphere at r = 3 mu / c^2; critical impact parameter sqrt(27) mu / c^2
        return {"diameter_rg": 2.0 * math.sqrt(27.0)}
