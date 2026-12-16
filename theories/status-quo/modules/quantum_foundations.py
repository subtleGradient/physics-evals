"""Quantum theory of two two-level systems measured far apart (evals/quantum).  Owner: pk-quantum.

Postulates used, all of textbook quantum mechanics (Dirac 1930, von Neumann 1932):
  Q1  the state of a pair is a density matrix on the tensor product of the two state spaces;
  Q2  a measurement with two outcomes is a pair of projectors; the probability of an outcome is the
      trace of the state with its projector (Born), and for two stations the projector is the tensor
      product of the local ones.
From these every number here is computed with explicit 4x4 matrices; no closed formula is typed.

What the postulates do not give is the apparatus: how pure the state is and how the two stations' axes
are aligned.  Where the question offers a calibration sample, those are fitted to it and the count is
returned as 'fitted'; the uncertainty returned is the uncertainty of that fit and nothing else.
"""
import math

import numpy as np
from pe_theory import Abstain, observable

I2 = np.eye(2)
SIGMA_Z = np.array([[1.0, 0.0], [0.0, -1.0]])
SIGMA_X = np.array([[0.0, 1.0], [1.0, 0.0]])
UP, DOWN = np.array([1.0, 0.0]), np.array([0.0, 1.0])
STATES = {      # up/down along the reference axis from which the analyser angles are measured
    "psi_minus": (np.kron(UP, DOWN) - np.kron(DOWN, UP)) / math.sqrt(2.0),
    "psi_plus": (np.kron(UP, DOWN) + np.kron(DOWN, UP)) / math.sqrt(2.0),
}
SPHERE_ANGLE_PER_ANALYSER_ANGLE = {"spin-1/2": 1.0, "photon-polarization": 2.0}


def spin_along(angle_rad):
    """Observable with outcomes +-1 along a direction at this angle from the reference axis (Q2)."""
    return math.cos(angle_rad) * SIGMA_Z + math.sin(angle_rad) * SIGMA_X


def correlation(state, alpha_rad, beta_rad):
    """<A B> for outcomes +-1 along the two directions (Q1, Q2)."""
    return float(state @ np.kron(spin_along(alpha_rad), spin_along(beta_rad)) @ state)


def basis(inputs):
    """For each of the four pairs of directions: the ideal correlation, and the ideal correlation with the
    second station's direction turned by a quarter turn.  A station whose axis is turned by eta measures
    cos(eta) of the first plus sin(eta) of the second."""
    try:
        state = STATES[inputs["state"]]
        factor = SPHERE_ANGLE_PER_ANALYSER_ANGLE[inputs["particle"]]
    except KeyError as missing:
        raise Abstain(f"no calculation for {missing}")
    p, q = [], []
    for a in inputs["alice_angles_deg"]:
        for b in inputs["bob_angles_deg"]:
            alpha, beta = math.radians(factor * a), math.radians(factor * b)
            p.append(correlation(state, alpha, beta))
            q.append(correlation(state, alpha, beta + math.pi / 2.0))
    return np.array(p), np.array(q)


def fit_visibility_and_offset(calibration):
    """Weighted least squares of E = A p + B q on the calibration correlators; A = V cos(eta), B = V sin(eta).
    Returns (A, B), their covariance.  White noise mixed into the state multiplies every correlation by V."""
    p, q = basis(calibration["inputs"])
    target = np.asarray(calibration["targets"]["correlators"], dtype=float)
    weight = 1.0 / np.asarray(calibration["sigma"]["correlators"], dtype=float) ** 2
    design = np.stack([p, q], axis=1)
    normal = design.T @ (design * weight[:, None])
    covariance = np.linalg.inv(normal)
    solution = covariance @ design.T @ (weight * target)
    visibility = math.hypot(*solution)
    if visibility > 1.0:                 # no state has more than the full correlation
        solution = solution / visibility
    return solution, covariance


@observable("bell.correlations")
def bell_correlations(inputs, ctx):
    p, q = basis(inputs)
    if not ctx.calibration:
        return {"correlators": p}
    (a, b), covariance = fit_visibility_and_offset(ctx.calibration)
    design = np.stack([p, q], axis=1)
    sigma = np.sqrt(np.einsum("ij,jk,ik->i", design, covariance, design))
    return {"correlators": a * p + b * q}, {"sigma": {"correlators": sigma}, "fitted": 2}


# ---- click probabilities of a photon pair behind two polarizers -------------------------------------------

def polarizer(angle_deg):
    """Projector on the linear polarization passed by a polarizer at this angle from the vertical.
    Basis: (H, V)."""
    theta = math.radians(angle_deg)
    passed = np.array([math.sin(theta), math.cos(theta)])
    return np.outer(passed, passed)


def pair_state(amplitude_hh, amplitude_vv, visibility):
    """a|HH> + b|VV>, normalized, with the coherence between the two terms reduced to 'visibility'."""
    norm = math.hypot(amplitude_hh, amplitude_vv)
    a, b = amplitude_hh / norm, amplitude_vv / norm
    hh, vv = np.kron([1.0, 0.0], [1.0, 0.0]), np.kron([0.0, 1.0], [0.0, 1.0])
    pure = np.outer(a * hh + b * vv, a * hh + b * vv)
    mixed = a * a * np.outer(hh, hh) + b * b * np.outer(vv, vv)
    return visibility * pure + (1.0 - visibility) * mixed


def ch_ratio_of(inputs, **changed):
    values = dict(inputs, **changed)
    rho = pair_state(values["amplitude_hh"], values["amplitude_vv"], values["visibility"])
    eta_a, eta_b = values["efficiency_alice"], values["efficiency_bob"]
    (a, a_prime), (b, b_prime) = values["alice_angles_deg"], values["bob_angles_deg"]

    def both(x, y):         # both photons pass
        return float(np.trace(rho @ np.kron(polarizer(x), polarizer(y))))

    def alice(x):
        return float(np.trace(rho @ np.kron(polarizer(x), I2)))

    def bob(y):
        return float(np.trace(rho @ np.kron(I2, polarizer(y))))

    # Per emitted pair, to first order in the pair probability per pulse and in the background per window:
    # a click needs the photon to pass and be detected, or a background count.
    click_click = lambda x, y: eta_a * eta_b * both(x, y)                                            # noqa: E731
    click_none = lambda x, y: eta_a * (alice(x) - eta_b * both(x, y)) + values["background_alice_per_pair"]   # noqa: E731
    none_click = lambda x, y: eta_b * (bob(y) - eta_a * both(x, y)) + values["background_bob_per_pair"]       # noqa: E731
    return click_click(a, b) / (click_none(a, b_prime) + none_click(a_prime, b) + click_click(a_prime, b_prime))


@observable("bell.ch_ratio")
def bell_ch_ratio(inputs, ctx):
    ratio = ch_ratio_of(inputs)
    # The uncertainty of this answer that comes from the stated uncertainty of the inputs.
    variance = 0.0
    for name in ("efficiency_alice", "efficiency_bob"):
        shifted = ch_ratio_of(inputs, **{name: inputs[name] + inputs.get("efficiency_error", 0.0)})
        variance += (shifted - ratio) ** 2
    relative = inputs.get("background_relative_error", 0.0)
    shifted = ch_ratio_of(inputs, background_alice_per_pair=inputs["background_alice_per_pair"] * (1.0 + relative),
                          background_bob_per_pair=inputs["background_bob_per_pair"] * (1.0 + relative))
    variance += (shifted - ratio) ** 2
    return {"ch_ratio": ratio}, {"sigma": {"ch_ratio": math.sqrt(variance)}}


# ---- correlations as one station's analysers are rotated by a bias voltage ---------------------------------

PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def scan_model(parameters, voltage, state, factor):
    """Four curves E_ij(U).  Station 1's two directions are at u_i + k U, station 2's at w_j (analyser
    angles, radians); each combination has its own contrast.  parameters = k, u_0, u_1, w_1, V_00..V_11
    (w_0 = 0: only differences of directions matter for these states)."""
    k, u0, u1, w1 = parameters[:4]
    contrast = parameters[4:8]
    u, w = (u0, u1), (0.0, w1)
    curves = []
    for index, (i, j) in enumerate(PAIRS):
        curves.append([contrast[index] * correlation(state, factor * (u[i] + k * x), factor * w[j]) for x in voltage])
    return np.array(curves)


@observable("bell.correlation_scan")
def bell_correlation_scan(inputs, ctx):
    from scipy.optimize import least_squares
    try:
        state = STATES[inputs["state"]]
        factor = SPHERE_ANGLE_PER_ANALYSER_ANGLE[inputs["particle"]]
    except KeyError as missing:
        raise Abstain(f"no calculation for {missing}")
    if not ctx.calibration:
        raise Abstain("the rotation per volt and the orientations at zero bias are properties of the apparatus: "
                      "without a calibration sample there is nothing to compute")
    cal = ctx.calibration
    voltage = np.asarray(cal["inputs"]["bias_voltage_v"], dtype=float)
    names = [f"e_{i}{j}" for i, j in PAIRS]
    target = np.array([cal["targets"][name] for name in names], dtype=float)
    sigma = np.array([cal["sigma"][name] for name in names], dtype=float)

    def residual(parameters):
        return ((scan_model(parameters, voltage, state, factor) - target) / sigma).ravel()

    # Starting points: a grid in the rotation per volt and in the three orientations (the problem is periodic).
    span = float(voltage.max() - voltage.min())
    best = None
    for turns in np.arange(0.25, 3.01, 0.25):                     # turns of the correlation over the scan
        k = turns * 2.0 * math.pi / (factor * span)
        for u0 in np.arange(0.0, 2.0 * math.pi / factor, math.pi / (4.0 * factor)):
            for du in (math.pi / (2.0 * factor), -math.pi / (2.0 * factor)):
                for w1 in (math.pi / (2.0 * factor), -math.pi / (2.0 * factor)):
                    start = np.array([k, u0, u0 + du, w1, 0.9, 0.9, 0.9, 0.9])
                    cost = float(np.sum(residual(start) ** 2))
                    if best is None or cost < best[0]:
                        best = (cost, start)
    lower = [-np.inf] * 4 + [0.0] * 4
    upper = [np.inf] * 4 + [1.0] * 4
    fit = least_squares(residual, best[1], bounds=(lower, upper))
    asked = np.asarray(inputs["bias_voltage_v"], dtype=float)
    curves = scan_model(fit.x, asked, state, factor)
    return {name: curves[index] for index, name in enumerate(names)}, {"fitted": 8}
