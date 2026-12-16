"""Bell tests: what a local medium says (0.2).

The manuscripts on measurement and on entangled pairs (P = https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex):

  Q1  A measuring device is an anisotropic boundary with an axis.  A defect that meets it ends "at aligned or
      anti-aligned orientations ... this discontinuous bifurcation derives quantum eigenstate convergence"
      (P#L1893-L1926, "Deterministic Eigenstates").  Read here as: the result is fixed by the orientation the
      defect arrives with; it ends along the analyser axis if it arrives within a quarter turn of it on the
      sphere of the two-level system, and against it otherwise.
  Q2  "An entangled emission does not create independent point-particles ...; it establishes a continuous loop"
      (P#L2267).  Read here as: the two members of a pair leave the source with one shared orientation
      (opposite for a singlet), uniformly distributed.
  Q3  The same entry says that changing one detector "redefines the integration limits" for the whole loop, so
      that Bell's assumption of independence fails.  But every disturbance of the medium travels at c or slower
      (one wave operator, P#L839-L844), and in these experiments each setting is chosen too late for anything
      travelling at c to reach the other station before its result is recorded.  With the settings free, the
      result at one station cannot depend on the other station's setting.  The entry stands in a section its
      author labels "a theoretical roadmap" (P#L2215) and gives no formula that yields a number.

Q1 and Q2 with the locality that Q3 cannot escape give, for a singlet and analyser directions at relative angle
theta on the sphere, E = -(1 - 2 |theta|/pi): a correlation that falls linearly with the angle.  It is Bell's own
example of a local model (1964), so where theories/local-hidden-variables uses that model the two rows give
the same numbers.  It reaches the CHSH bound S = 2 and cannot exceed it.

What this module does not claim.  Q1 as read here passes or blocks a photon of known polarization with
certainty, where Malus's law is observed photon by photon.  The alternative reading, a click with probability
cos^2 (which the manuscripts derive for the transmitted energy, P#L1897-L1906), gives correlations half as
large (S = sqrt 2) and fails by more.  The deterministic reading is the one more favourable to the model.
"""
import math

import numpy as np
from pe_theory import Abstain, observable

SPHERE_ANGLE_PER_ANALYSER_ANGLE = {"spin-1/2": 1.0, "photon-polarization": 2.0}
SECOND_STATION_SIGN = {"psi_minus": -1.0, "psi_plus": 1.0}      # psi_plus: the second orientation is mirrored in the reference axis


def linear_correlation(theta):
    """Mean of A B over a uniformly distributed shared orientation, with A = sign cos(a - lambda) and
    B = -sign cos(b - lambda): -(1 - 2 |theta|/pi) for theta = a - b wrapped to a half turn either way."""
    wrapped = (np.asarray(theta, dtype=float) + math.pi) % (2.0 * math.pi) - math.pi
    return -(1.0 - 2.0 * np.abs(wrapped) / math.pi)


def relative_angles(inputs, offset=0.0):
    try:
        factor = SPHERE_ANGLE_PER_ANALYSER_ANGLE[inputs["particle"]]
        sign = SECOND_STATION_SIGN[inputs["state"]]
    except KeyError as missing:
        raise Abstain(f"out of scope: no statement of the model for {missing}")
    return np.array([math.radians(factor * a) + sign * (math.radians(factor * b) + offset)
                     for a in inputs["alice_angles_deg"] for b in inputs["bob_angles_deg"]])


@observable("bell.correlations")
def bell_correlations(inputs, ctx):
    """E = -V (1 - 2 |theta|/pi).  The apparatus is not the model's to predict: a contrast V <= 1 and an offset
    between the two laboratories' axes are taken from the calibration sample when one is offered (two numbers,
    as every row may)."""
    contrast, offset, fitted = 1.0, 0.0, 0
    if ctx.calibration:
        cal = ctx.calibration
        target = np.asarray(cal["targets"]["correlators"], dtype=float)
        weight = 1.0 / np.asarray(cal["sigma"]["correlators"], dtype=float) ** 2
        best = None
        for step in range(-900, 901):                                   # offsets in steps of a tenth of a degree
            trial = math.radians(step / 10.0)
            shape = linear_correlation(relative_angles(cal["inputs"], trial))
            scale = min(1.0, max(0.0, float((weight * shape * target).sum() / (weight * shape * shape).sum())))
            cost = float((weight * (scale * shape - target) ** 2).sum())
            if best is None or cost < best[0]:
                best = (cost, scale, trial)
        _, contrast, offset = best
        fitted = 2
    return {"correlators": contrast * linear_correlation(relative_angles(inputs, offset))}, {"fitted": fitted}


def passes(axis_from_vertical_deg, polarizer_from_vertical_deg):
    """Q1 for a photon: it passes if its axis is within an eighth of a turn of the polarizer's (a quarter turn on the sphere)."""
    return abs(math.cos(math.radians(polarizer_from_vertical_deg - axis_from_vertical_deg))) > math.sqrt(0.5)


@observable("bell.ch_ratio")
def bell_ch_ratio(inputs, ctx):
    """The state a|HH> + b|VV> has no counterpart with amplitudes in a model of orientations.  Read here as: a
    pair leaves with both axes horizontal (probability a^2) or both vertical (b^2).  Each photon passes its
    polarizer by Q1 and then clicks with the station's efficiency; a background click is added to the one-click
    terms (coincidences of a background click with anything are of second order in the pair probability and are
    dropped).  Whatever the reading, a local model cannot exceed R = 1 (Clauser and Horne 1974)."""
    weights = {90.0: inputs["amplitude_hh"] ** 2, 0.0: inputs["amplitude_vv"] ** 2}      # axis from vertical: probability
    eta_a, eta_b = inputs["efficiency_alice"], inputs["efficiency_bob"]
    (a, a2), (b, b2) = inputs["alice_angles_deg"], inputs["bob_angles_deg"]

    def both(x, y):
        return sum(w * passes(axis, x) * passes(axis, y) for axis, w in weights.items()) * eta_a * eta_b

    def alice_only(x, y):
        return sum(w * passes(axis, x) * eta_a * (1.0 - passes(axis, y) * eta_b) for axis, w in weights.items()) + inputs["background_alice_per_pair"]

    def bob_only(x, y):
        return sum(w * (1.0 - passes(axis, x) * eta_a) * passes(axis, y) * eta_b for axis, w in weights.items()) + inputs["background_bob_per_pair"]

    denominator = alice_only(a, b2) + bob_only(a2, b) + both(a2, b2)
    if denominator <= 0.0:
        raise Abstain("out of scope: no click is predicted in any term of the ratio")
    return {"ch_ratio": both(a, b) / denominator}


PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]


@observable("bell.correlation_scan")
def bell_correlation_scan(inputs, ctx):
    """E_ij(U) = -V (1 - 2 |theta_ij(U)|/pi) with theta_ij = beta_j - alpha_i + k U on the sphere.

    The orientations at zero bias, the rotation per volt and the contrast belong to the apparatus and are taken
    from the calibration rows: one phase per combination of switch positions, found by a grid search for each
    trial k, then made consistent with one orientation per station and switch position (the four phases of a
    local model satisfy phi_00 - phi_01 - phi_10 + phi_11 = 0), then one contrast V <= 1.  Five numbers."""
    if not ctx.calibration:
        raise Abstain("out of scope without the calibration rows: the orientations and the rotation per volt are not given")
    if inputs.get("particle") not in SPHERE_ANGLE_PER_ANALYSER_ANGLE or inputs.get("state") != "psi_minus":
        raise Abstain("out of scope: no statement of the model for this particle or state")
    cal = ctx.calibration
    voltage = np.asarray(cal["inputs"]["bias_voltage_v"], dtype=float)
    names = [f"e_{i}{j}" for i, j in PAIRS]
    target = np.array([cal["targets"][name] for name in names], dtype=float)
    weight = 1.0 / np.array([cal["sigma"][name] for name in names], dtype=float) ** 2
    span = float(voltage.max() - voltage.min())
    phases = np.radians(np.arange(0.0, 360.0, 1.0))

    def free_phases(rate):
        """Best phase of each of the four curves for a rotation rate (radians on the sphere per volt), and the total cost."""
        shapes = linear_correlation(phases[:, None] + rate * voltage[None, :])               # (phase, voltage)
        costs = np.array([((target[row][None, :] - shapes) ** 2 * weight[row][None, :]).sum(axis=1) for row in range(4)])
        return phases[costs.argmin(axis=1)], float(costs.min(axis=1).sum())

    rates = [2.0 * math.pi * turns / span for turns in np.arange(0.2, 3.0, 0.005)]
    rate = min(rates, key=lambda value: free_phases(value)[1])
    phi, _ = free_phases(rate)
    closure = math.remainder(phi[0] - phi[1] - phi[2] + phi[3], 2.0 * math.pi)             # zero for one orientation per station and switch
    phi = phi - np.array([1.0, -1.0, -1.0, 1.0]) * closure / 4.0
    shape = linear_correlation(phi[:, None] + rate * voltage[None, :])
    contrast = min(1.0, max(0.0, float((weight * shape * target).sum() / (weight * shape * shape).sum())))
    asked = np.asarray(inputs["bias_voltage_v"], dtype=float)
    curves = contrast * linear_correlation(phi[:, None] + rate * asked[None, :])
    return {name: curves[index] for index, name in enumerate(names)}, {"fitted": 5}


@observable("ghz.fourth_correlation")
def ghz_fourth_correlation(inputs, ctx):
    """Four particles, each measured in one of two bases.  By Q1 each particle arrives with a definite result for
    either measurement, and by Q3 that result cannot depend on what is measured on the others.  When the asked
    combination of bases is, particle by particle, the odd one out of the three given combinations, the asked
    product of results is, event by event, the product of the three given products (every other value appears
    twice and squares to one): d = a b c.  For numbers +-1, a b c >= a + b + c - 2, so <d> >= <a> + <b> + <c> - 2.
    The model's statements fix no more than this; the fork answers the end of the allowed interval that lies
    nearest to a negative result, the most favourable it can give.  This is the relation every local model
    obeys, and the same answer as theories/local-hidden-variables."""
    given = inputs["given_bases"].split(",")
    asked = inputs["asked_basis"]
    if len(given) != 3 or any(len(bases) != len(asked) for bases in given):
        raise Abstain("out of scope: the relation needs three given combinations of the asked length")
    for position, letter in enumerate(asked):
        letters = [bases[position] for bases in given]
        if [candidate for candidate in sorted(set(letters)) if letters.count(candidate) % 2 == 1] != [letter]:
            raise Abstain("out of scope: the asked combination is not the product of the three given ones")
    return {"correlation": max(-1.0, float(sum(inputs["given_correlations"])) - 2.0)}
