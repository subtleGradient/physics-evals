"""The Bell and GHZ evals, from the medium of modules/junction.py (C1-C3, A1).

Every number is computed from a coupling and the analysers' ports; no closed formula for a correlation is
typed.  Where the eval offers a calibration sample the apparatus (A1) is fitted to it and the count returned.
"""
import math

import numpy as np
from pe_theory import Abstain, observable

from junction import (correlators, coupling, fit_apparatus, ports, share, string_and_factor,
                      string_correlation)


@observable("bell.correlations")
def bell_correlations(inputs, ctx):
    string_and_factor(inputs)
    if not ctx.calibration:
        return {"correlators": correlators(inputs)}          # an apparatus that is not described: intact strings
    (visibility, eta), covariance = fit_apparatus(ctx.calibration)
    centre = correlators(inputs, visibility, eta)
    step = np.sqrt(np.diag(covariance)) * 1e-3 + 1e-9
    jac = np.stack([(correlators(inputs, visibility + step[0], eta) - centre) / step[0],
                    (correlators(inputs, visibility, eta + step[1]) - centre) / step[1]], axis=1)
    sigma = np.sqrt(np.einsum("ij,jk,ik->i", jac, covariance, jac))
    return {"correlators": centre}, {"sigma": {"correlators": sigma}, "fitted": 2}


# ---- the click ratio of NIST: a stretched string, lossy detectors ------------------------------------------

def stretched_string(amplitude_hh, amplitude_vv):
    """C2 for a|H,H> + b|V,V>: a string whose gradient stretches the director along H by a and along V by b
    (basis H, V); a = b would be a mirror-free, turn-free string, a != b a sheared one."""
    norm = math.hypot(amplitude_hh, amplitude_vv)
    return np.diag([amplitude_hh / norm, amplitude_vv / norm])


def passed(angle_deg):
    """The port a polarizer passes, at this angle from the vertical (basis H, V)."""
    t = math.radians(angle_deg)
    return np.array([math.sin(t), math.cos(t)])


def ch_ratio_of(inputs, **changed):
    v = dict(inputs, **changed)
    F = stretched_string(v["amplitude_hh"], v["amplitude_vv"])
    V = v["visibility"]
    # A1 for this source: a fraction V of the strings are intact; in the rest the string has kept its two
    # stretched directions but lost the coupling between them (each end is H or V with odds a^2 : b^2).
    torn = [np.diag([F[0, 0], 0.0]), np.diag([0.0, F[1, 1]])]

    def through(displacements):
        return V * share(F, displacements) + (1 - V) * sum(share(T, displacements) for T in torn)

    def both(x, y):                     # both ends pass
        return through([passed(x), passed(y)])

    def one(x, end):                    # this end passes, the other end anywhere (its H and V ports)
        e = passed(x)
        return sum(through([e, f] if end == 0 else [f, e]) for f in (np.array([1.0, 0.0]), np.array([0.0, 1.0])))

    eta_a, eta_b = v["efficiency_alice"], v["efficiency_bob"]
    bg_a, bg_b = v["background_alice_per_pair"], v["background_bob_per_pair"]
    (a, a2), (b, b2) = v["alice_angles_deg"], v["bob_angles_deg"]
    # A2: a detector clicks for a passed end with its efficiency, whatever the medium's hidden phase (the
    # efficiencies are the measured ones; nothing selects events by the phase), and on its own at the
    # background rate.  Per emitted pair, to first order in the background.
    cc = lambda x, y: eta_a * eta_b * both(x, y)                                     # noqa: E731
    c0 = lambda x, y: eta_a * (one(x, 0) - eta_b * both(x, y)) + bg_a                # noqa: E731
    oc = lambda x, y: eta_b * (one(y, 1) - eta_a * both(x, y)) + bg_b                # noqa: E731
    return cc(a, b) / (c0(a, b2) + oc(a2, b) + cc(a2, b2))


@observable("bell.ch_ratio")
def bell_ch_ratio(inputs, ctx):
    ratio = ch_ratio_of(inputs)
    variance = 0.0
    for name in ("efficiency_alice", "efficiency_bob"):
        variance += (ch_ratio_of(inputs, **{name: inputs[name] + inputs.get("efficiency_error", 0.0)}) - ratio) ** 2
    rel = inputs.get("background_relative_error", 0.0)
    variance += (ch_ratio_of(inputs, background_alice_per_pair=inputs["background_alice_per_pair"] * (1 + rel),
                             background_bob_per_pair=inputs["background_bob_per_pair"] * (1 + rel)) - ratio) ** 2
    return {"ch_ratio": ratio}, {"sigma": {"ch_ratio": math.sqrt(variance)}}


# ---- Innsbruck: one station's analysers turned by a voltage -----------------------------------------------

PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def scan_curves(x, voltage, F, factor):
    """E_ij(U) with station 1 at u_i + k U and station 2 at w_j (analyser angles, radians; w_0 = 0).  The
    contrast of a pair is the intact fraction times the contrast of each of its two analysers (A1'): an
    analyser that leaks a share of the wrong port lowers every correlation it takes part in by one factor.
    Only the products are measurable: V_00 = c, V_01 = c y, V_10 = c x, V_11 = c x y.
    x = k, u_0, u_1, w_1, c, x, y."""
    k, u0, u1, w1, c, gx, gy = x
    u, w = (u0, u1), (0.0, w1)
    contrast = {(0, 0): c, (0, 1): c * gy, (1, 0): c * gx, (1, 1): c * gx * gy}
    return np.array([[contrast[i, j] * string_correlation(F, factor * (u[i] + k * U), factor * w[j])
                      for U in voltage] for i, j in PAIRS])


@observable("bell.correlation_scan")
def bell_correlation_scan(inputs, ctx):
    from scipy.optimize import least_squares
    F, factor = string_and_factor(dict(inputs, alice_angles_deg=[], bob_angles_deg=[]))
    if not ctx.calibration:
        raise Abstain("the turn per volt and the analysers' zero-bias orientations are the apparatus's; "
                      "without the calibration rows there is nothing to compute")
    cal = ctx.calibration
    voltage = np.asarray(cal["inputs"]["bias_voltage_v"], dtype=float)
    names = [f"e_{i}{j}" for i, j in PAIRS]
    target = np.array([cal["targets"][n] for n in names], dtype=float)
    sigma = np.array([cal["sigma"][n] for n in names], dtype=float)

    def residual(x):
        return ((scan_curves(x, voltage, F, factor) - target) / sigma).ravel()

    span = float(voltage.max() - voltage.min())
    quarter = math.pi / (2.0 * factor)
    starts = [np.array([turns * 2.0 * math.pi / (factor * span), u0, u0 + du, w1, 0.9, 1.0, 1.0])
              for turns in np.arange(0.25, 3.01, 0.25)
              for u0 in np.arange(0.0, 4.0 * quarter, quarter / 2.0)
              for du in (quarter, -quarter) for w1 in (quarter, -quarter)]
    start = min(starts, key=lambda s: float(np.sum(residual(s) ** 2)))
    fit = least_squares(residual, start, bounds=([-np.inf] * 4 + [0.0, 0.0, 0.0], [np.inf] * 4 + [1.0, 2.0, 2.0]))
    curves = scan_curves(fit.x, np.asarray(inputs["bias_voltage_v"], dtype=float), F, factor)
    return {n: curves[i] for i, n in enumerate(names)}, {"fitted": 7}


# ---- GHZ: a junction of four legs --------------------------------------------------------------------------

H, V_ = np.array([1.0, 0.0], dtype=complex), np.array([0.0, 1.0], dtype=complex)


def outer(*vectors):
    out = np.array(1.0 + 0j)
    for v in vectors:
        out = np.multiply.outer(out, v)
    return out


# C2 for a four-leg junction: the coupling energy is quartic, one factor per leg.  "ghz4_hvvh" is the junction
# whose legs move H,V,V,H or V,H,H,V together, in phase.
JUNCTIONS = {"ghz4_hvvh": (outer(H, V_, V_, H) + outer(V_, H, H, V_)) / math.sqrt(2.0)}
# The ports of the eval's two analysers, as phasors of the end's displacement: x is the linear diagonal pair,
# y the circular pair (the two components a quarter period apart).
PORTS = {"x": {+1: (H + V_) / math.sqrt(2.0), -1: (H - V_) / math.sqrt(2.0)},
         "y": {+1: (H + 1j * V_) / math.sqrt(2.0), -1: (H - 1j * V_) / math.sqrt(2.0)}}


def junction_product(T, bases):
    """<product of the n results> = sum over port choices of (product of signs) x share (C3)."""
    total = 0.0
    for signs in np.ndindex(*(2,) * len(bases)):
        s = [1 - 2 * k for k in signs]
        total += math.prod(s) * share(T, [PORTS[b][si] for b, si in zip(bases, s)])
    return total


@observable("ghz.fourth_correlation")
def ghz_fourth_correlation(inputs, ctx):
    if inputs.get("convention") != "x-linear45-y-circular" or inputs.get("state") not in JUNCTIONS:
        raise Abstain("no junction for this state or convention")
    T = JUNCTIONS[inputs["state"]]
    given = [junction_product(T, b) for b in inputs["given_bases"].split(",")]
    measured = np.asarray(inputs["given_correlations"], dtype=float)
    errors = np.asarray(inputs["given_errors"], dtype=float)
    if min(abs(g) for g in given) < 0.5:
        raise Abstain("a given product is not fixed by this junction: it says nothing about the intact fraction")
    # A1: one intact fraction for all four products, from the three given ones weighted by their errors.
    w = 1.0 / errors ** 2
    intact = float(np.sum(w * measured / np.array(given)) / np.sum(w))
    asked = junction_product(T, inputs["asked_basis"])
    return {"correlation": intact * asked}, {"sigma": {"correlation": abs(asked) / math.sqrt(float(np.sum(w)))}}
