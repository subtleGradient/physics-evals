"""Adapters for weak-field gravity ("solar").

Two low-level capabilities feed the observables:

  gravity.static_metric   dA, dB, dC of the line element outside a point mass
  gravity.ppn             gamma, beta, alpha1, alpha2, alpha3, xi

From the static metric, under the assumption "test bodies, light, clocks and
gyroscope axes follow the geometry of the supplied metric" (geodesics, proper
time, parallel transport):

  gravity.clock.redshift                 exact and local: sqrt(g_tt) at the two radii
  gravity.gyroscope.geodetic_precession  exact and local: circular geodesic + parallel transport
  gravity.orbit.periapsis_advance        first post-Newtonian order, through gamma and beta
  gravity.light.deflection               first post-Newtonian order, through gamma
  gravity.light.time_delay               first post-Newtonian order, through gamma

gamma and beta are read off the metric numerically, in a way that does not
depend on the theory's radial coordinate (see _expansion).  That step assumes
the metric is scale-free: a function of mu/(r c^2) only, analytic at zero.  The
adapter checks this and declines otherwise (a theory with its own length scale
must answer the observables itself).

From gravity.ppn (Will 2014, Living Rev. Relativ. 17, 4: Eqs. 61-69):
the same observables plus frame dragging (needs alpha1) and the Nordtvedt effect
(needs beta, gamma, xi, alpha1, alpha2).  Where a theory supplies both levels, the clock and
gyroscope adapters use the metric (exact, local) and the three post-Newtonian ones use the
declared PPN parameters.  The static metric alone does NOT give
those two: they involve the field of a rotating body and of a self-gravitating
body, which a one-body static metric does not contain.

Run 'python3 -m pe.adapters.solar' for the self-test (Schwarzschild in three
coordinate systems, PPN metrics with gamma, beta != 1).
"""
from __future__ import annotations

import math

import numpy as np

from . import adapter

GEODESIC = ("test bodies, light, clocks and gyroscope axes follow the geometry of the supplied static metric "
            "(geodesics, proper time, parallel transport)")
SCALE_FREE = GEODESIC + "; the metric is a scale-free analytic function of mu/(r c^2); first post-Newtonian order"
PPN = "a metric theory with a post-Newtonian limit in Will's PPN form (total momentum conserved); first post-Newtonian order"

# -- reading the static metric ------------------------------------------------------------

_X_LO, _X_HI, _NODES, _DEGREE = 1.0e-4, 2.0e-2, 14, 9


def _declined(reason):
    from ..theory import TheoryDeclined      # imported late: pe.theory imports this package
    return TheoryDeclined(reason)


def _expansion(ask, const, mu):
    """Leading coefficients of the metric deviations in x = mu/(r c^2):
        dA = a1 x + a2 x^2 + ...,   dB = b1 x + ...,   dC = c1 x + ...
    and from them, independently of the radial coordinate used by the theory,
        kappa = -a1/2                 (Kepler constant of the metric's orbits) / mu
        gamma = -b1/a1
        beta  = gamma + (2 a2 + a1 c1)/a1^2
    Derivation: with the areal radius R = r sqrt(1 + dC) and V = kappa mu/(R c^2), any metric
    of PPN form reads  -g_tt = 1 - 2V + 2(beta - gamma)V^2 + ...,  g_RR = 1 + 2 gamma V + ... .
    The coefficients come from a polynomial fit at Chebyshev nodes in x in [1e-4, 2e-2], where
    double-precision deviations resolve the second order to about 1e-12."""
    c = const["c"]
    m = mu / (c * c)
    k = np.arange(_NODES)
    t = np.cos(math.pi * (k + 0.5) / _NODES)
    x = 0.5 * (_X_HI + _X_LO) + 0.5 * (_X_HI - _X_LO) * t
    series = {}
    for scale in (1.0, 7.25):                 # same x at two different (mu, r): scale-free check
        out = ask("gravity.static_metric", mu=mu * scale, r=(m * scale) / x)
        series[scale] = [np.asarray(out[key], dtype=float) for key in ("dA", "dB", "dC")]
    for first, second in zip(series[1.0], series[7.25]):
        size = np.max(np.abs(first)) + 1e-300
        if not np.all(np.isfinite(first)) or np.max(np.abs(first - second)) > 1e-8 * size:
            raise _declined("the static metric is not a scale-free function of mu/(r c^2): "
                            "the solar adapters do not apply; answer the observable directly")
    coefficients = []
    for values in series[1.0]:
        fit = np.polynomial.chebyshev.Chebyshev.fit(x, values / x, _DEGREE, domain=[_X_LO, _X_HI])
        poly = fit.convert(kind=np.polynomial.Polynomial, domain=[-1.0, 1.0], window=[-1.0, 1.0])
        coefficients.append(poly.coef)
    (a1, a2), b1, c1 = coefficients[0][:2], coefficients[1][0], coefficients[2][0]
    if not abs(a1) > 1e-6:
        raise _declined("the static metric has no Newtonian limit (dA does not fall as 1/r)")
    gamma = -b1 / a1
    return {"kappa": -0.5 * a1, "gamma": gamma, "beta": gamma + (2.0 * a2 + a1 * c1) / (a1 * a1)}


def _dlog(ask, mu, r, h=2.0e-3):
    """Metric deviations at r and their logarithmic derivatives r d/dr (five-point stencil)."""
    steps = np.array([-2.0, -1.0, 0.0, 1.0, 2.0])
    out = ask("gravity.static_metric", mu=mu, r=r * np.exp(h * steps))
    weights = np.array([1.0, -8.0, 0.0, 8.0, -1.0]) / (12.0 * h)
    values = {key: float(np.asarray(out[key], dtype=float)[2]) for key in ("dA", "dB", "dC")}
    slopes = {key: float(weights @ np.asarray(out[key], dtype=float)) for key in ("dA", "dB", "dC")}
    return values, slopes


# -- post-Newtonian formulas (Will 2014) -----------------------------------------------------

def _periapsis(const, mu, a, e, gamma, beta, kappa=1.0):
    c = const["c"]
    return 6.0 * math.pi * kappa * mu / (c * c * a * (1.0 - e * e)) * (2.0 + 2.0 * gamma - beta) / 3.0


def _deflection(const, mu, b, gamma, kappa=1.0):
    c = const["c"]
    return 0.5 * (1.0 + gamma) * 4.0 * kappa * mu / (c * c * np.asarray(b, dtype=float))


def _time_delay(const, mu, r_emit, r_recv, b, gamma, kappa=1.0):
    """(1 + gamma) mu/c^3 ln[(r_e + r_r + D)/(r_e + r_r - D)], D the emitter-receiver distance
    (Will 2014 Eq. 62, one way).  For b << r this is (1 + gamma) mu/c^3 ln(4 r_e r_r / b^2)."""
    c = const["c"]
    b = np.asarray(b, dtype=float)
    le, lr = np.sqrt(r_emit ** 2 - b ** 2), np.sqrt(r_recv ** 2 - b ** 2)
    # (r_e + r_r - D) computed without cancellation: r - sqrt(r^2 - b^2) = b^2/(r + sqrt(r^2 - b^2))
    small = b ** 2 / (r_emit + le) + b ** 2 / (r_recv + lr)
    return (1.0 + gamma) * kappa * mu / c ** 3 * np.log((r_emit + r_recv + le + lr) / small)


def _geodetic(const, mu, r, gamma, kappa=1.0):
    c = const["c"]
    return (gamma + 0.5) * kappa * mu / (c * c * r) * math.sqrt(kappa * mu / r ** 3)


# -- from the static metric ---------------------------------------------------------------------

@adapter(provides="gravity.clock.redshift", requires=["gravity.static_metric"],
         assumes="clocks at rest tick proper time of the supplied static metric; the given distances are the "
                 "theory's radial coordinate (differences are of relative order mu/(r c^2))")
def redshift_from_metric(ask, const, mu, r1, r2):
    a1 = np.asarray(ask("gravity.static_metric", mu=mu, r=np.atleast_1d(np.asarray(r1, dtype=float)))["dA"])
    a2 = np.asarray(ask("gravity.static_metric", mu=mu, r=np.atleast_1d(np.asarray(r2, dtype=float)))["dA"])
    rate = np.expm1(0.5 * (np.log1p(a2) - np.log1p(a1)))           # sqrt(A2/A1) - 1 without cancellation
    return {"rate_difference": rate.reshape(np.shape(r1))}


@adapter(provides="gravity.gyroscope.geodetic_precession", requires=["gravity.static_metric"],
         assumes=GEODESIC + "; the orbit radius is the theory's radial coordinate")
def geodetic_from_metric(ask, const, mu, r):
    """Exact for any static spherically symmetric metric.  With areal radius R, -g_tt = A, g_RR = B_R:
    a gyroscope on a circular geodesic precesses by 2 pi [1 - sqrt((1 - R A'/(2A))/B_R)] per orbit,
    and the orbit has (dphi/dt)^2 = c^2 A'/(2R).  Written here in the theory's own coordinate."""
    c = const["c"]
    v, s = _dlog(ask, mu, float(r))
    k = 0.5 * s["dC"] / (1.0 + v["dC"])                       # R'/sqrt(C) - 1, with ' = d/dr
    u = 0.5 * s["dA"] / ((1.0 + v["dA"]) * (1.0 + k))          # R A_R / (2A)
    log_q = math.log1p(-u) + math.log1p(v["dC"]) + 2.0 * math.log1p(k) - math.log1p(v["dB"])
    omega2 = c * c * s["dA"] / (2.0 * r * r * (1.0 + v["dC"]) * (1.0 + k))
    if not omega2 > 0.0:
        raise _declined("no circular orbit at this radius in the supplied metric")
    return {"rate": math.sqrt(omega2) * -math.expm1(0.5 * log_q)}


# -- post-Newtonian observables: from declared PPN parameters first, else from the metric ---------
# (Registration order is the order of preference.  A theory that states its PPN parameters is
# taken at its word; one that gives only a static metric has gamma and beta read off it.)

@adapter(provides="gravity.orbit.periapsis_advance", requires=["gravity.ppn"],
         assumes=PPN + "; test body (mass-ratio terms dropped)")
def periapsis_from_ppn(ask, const, mu, a, e):
    p = ask("gravity.ppn")
    return {"advance_per_orbit": _periapsis(const, mu, a, e, p["gamma"], p["beta"])}


@adapter(provides="gravity.light.deflection", requires=["gravity.ppn"], assumes=PPN)
def deflection_from_ppn(ask, const, mu, b):
    return {"angle": _deflection(const, mu, b, ask("gravity.ppn")["gamma"])}


@adapter(provides="gravity.light.time_delay", requires=["gravity.ppn"], assumes=PPN)
def time_delay_from_ppn(ask, const, mu, r_emit, r_recv, b):
    return {"delay": _time_delay(const, mu, r_emit, r_recv, b, ask("gravity.ppn")["gamma"])}


@adapter(provides="gravity.orbit.periapsis_advance", requires=["gravity.static_metric"], assumes=SCALE_FREE)
def periapsis_from_metric(ask, const, mu, a, e):
    p = _expansion(ask, const, mu)
    return {"advance_per_orbit": _periapsis(const, mu, a, e, p["gamma"], p["beta"], p["kappa"])}


@adapter(provides="gravity.light.deflection", requires=["gravity.static_metric"], assumes=SCALE_FREE)
def deflection_from_metric(ask, const, mu, b):
    p = _expansion(ask, const, mu)
    return {"angle": _deflection(const, mu, b, p["gamma"], p["kappa"])}


@adapter(provides="gravity.light.time_delay", requires=["gravity.static_metric"], assumes=SCALE_FREE)
def time_delay_from_metric(ask, const, mu, r_emit, r_recv, b):
    p = _expansion(ask, const, mu)
    return {"delay": _time_delay(const, mu, r_emit, r_recv, b, p["gamma"], p["kappa"])}


# -- the rest from the PPN parameters ----------------------------------------------------------

@adapter(provides="gravity.clock.redshift", requires=["gravity.ppn"],
         assumes="any metric theory: clocks tick proper time, g_tt = -(1 - 2 mu/(r c^2)) at first order")
def redshift_from_ppn(ask, const, mu, r1, r2):
    ask("gravity.ppn")                                          # the theory must be a metric theory
    c = const["c"]
    r1, r2 = np.asarray(r1, dtype=float), np.asarray(r2, dtype=float)
    return {"rate_difference": mu / (c * c) * (1.0 / r1 - 1.0 / r2)}


@adapter(provides="gravity.gyroscope.geodetic_precession", requires=["gravity.ppn"], assumes=PPN)
def geodetic_from_ppn(ask, const, mu, r):
    return {"rate": _geodetic(const, mu, r, ask("gravity.ppn")["gamma"])}


@adapter(provides="gravity.gyroscope.frame_dragging", requires=["gravity.ppn"], assumes=PPN)
def frame_dragging_from_ppn(ask, const, mu, j, r):
    """Schiff precession averaged over a circular polar orbit, mu j/(2 c^2 r^3) in general relativity,
    times (1 + gamma + alpha1/4)/2 (Will 2014 Eq. 69)."""
    p = ask("gravity.ppn")
    c = const["c"]
    return {"rate": 0.5 * (1.0 + p["gamma"] + 0.25 * p["alpha1"]) * mu * j / (2.0 * c * c * r ** 3)}


@adapter(provides="gravity.free_fall.self_gravity", requires=["gravity.ppn"], assumes=PPN)
def nordtvedt_from_ppn(ask, const, s1, s2):
    """m_grav/m_inertial = 1 + eta s with eta = 4 beta - gamma - 3 - 10 xi/3 - alpha1 + 2 alpha2/3
    (Will 2014 Eq. 66 with zeta_1 = zeta_2 = 0)."""
    p = ask("gravity.ppn")
    eta = 4.0 * p["beta"] - p["gamma"] - 3.0 - 10.0 * p["xi"] / 3.0 - p["alpha1"] + 2.0 * p["alpha2"] / 3.0
    return {"eotvos": eta * (np.asarray(s1, dtype=float) - np.asarray(s2, dtype=float))}


# -- self-test ------------------------------------------------------------------------------------

def _selftest():
    from .. import constants
    const = constants.in_system()
    c = const["c"]

    def metric(kind, gamma=1.0, beta=1.0):
        def ask(name, mu=None, r=None):
            assert name == "gravity.static_metric"
            x = mu / (np.asarray(r, dtype=float) * c * c)
            if kind == "areal":                    # Schwarzschild, areal radius
                return {"dA": -2 * x, "dB": 2 * x / (1 - 2 * x), "dC": 0 * x}
            if kind == "isotropic":                # Schwarzschild, isotropic radius
                return {"dA": -2 * x / (1 + x / 2) ** 2, "dB": np.expm1(4 * np.log1p(x / 2)),
                        "dC": np.expm1(4 * np.log1p(x / 2))}
            if kind == "harmonic":                 # Schwarzschild, harmonic radius r = R - m
                return {"dA": -2 * x / (1 + x), "dB": 2 * x / (1 - x), "dC": 2 * x + x * x}
            if kind == "ppn":                      # Eddington-Robertson-Schiff, isotropic
                return {"dA": -2 * x + 2 * beta * x * x, "dB": 2 * gamma * x, "dC": 2 * gamma * x}
            if kind == "ppn-shifted":              # the same geometry in r' = rho - 3 m
                rho = np.asarray(r, dtype=float) + 3 * mu / (c * c)
                y = mu / (rho * c * c)
                return {"dA": -2 * y + 2 * beta * y * y, "dB": 2 * gamma * y,
                        "dC": 2 * gamma * y + (1 + 2 * gamma * y) * np.expm1(2 * np.log1p(3 * x))}
            if kind == "yukawa":
                return {"dA": -2 * x * (1 + 0.1 * np.exp(-np.asarray(r) / 1.0e9)), "dB": 2 * x, "dC": 2 * x}
            raise ValueError(kind)
        return ask

    mu_sun, mu_earth = 1.32712440018e20, 3.986004418e14
    worst = 0.0
    for kind, g, b in [("areal", 1, 1), ("isotropic", 1, 1), ("harmonic", 1, 1), ("ppn", 0.7, 1.4),
                       ("ppn-shifted", 0.7, 1.4), ("ppn-shifted", 1.0, 0.0)]:
        p = _expansion(metric(kind, g, b), const, mu_sun)
        worst = max(worst, abs(p["gamma"] - g), abs(p["beta"] - b), abs(p["kappa"] - 1))
        print(f"{kind:12s} gamma {p['gamma']:.12f} beta {p['beta']:.12f} kappa {p['kappa']:.12f}")
        r = 7.0e6
        exact = geodetic_from_metric(metric(kind, g, b), const, mu_earth, r)["rate"]
        first = _geodetic(const, mu_earth, r, g)
        worst = max(worst, abs(exact / first - 1) * 1e-3)      # agree to first order: relative 1e-9 expected
        print(f"{'':12s} geodetic exact/first-order - 1 = {exact / first - 1:+.2e}")
        z = redshift_from_metric(metric(kind, g, b), const, mu_earth, np.array([6.4e6]), np.array([2.0e7]))
        first = mu_earth / c ** 2 * (1 / 6.4e6 - 1 / 2.0e7)
        print(f"{'':12s} redshift exact/first-order - 1 = {z['rate_difference'][0] / first - 1:+.2e}")
        worst = max(worst, abs(z["rate_difference"][0] / first - 1) * 1e-3)
    try:
        _expansion(metric("yukawa"), const, mu_sun)
        raise SystemExit("FAILED: a metric with a length scale was not declined")
    except Exception as error:
        if type(error).__name__ != "TheoryDeclined":
            raise
        print("yukawa       declined, as it should be")
    if worst > 1e-9:
        raise SystemExit(f"FAILED: worst deviation {worst:.3e}")
    print(f"ok (worst deviation {worst:.1e})")


if __name__ == "__main__":
    _selftest()
