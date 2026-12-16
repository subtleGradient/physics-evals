"""Local realism: each particle carries instructions, and a result depends only on them and on the local
setting (Einstein, Podolsky and Rosen 1935 as a programme; Bell 1964 as a theorem about it).

A class of theories does not predict a number; it sets bounds.  This row answers every question with the
MOST GENEROUS local answer, so that a failure of this row is a failure of the class:

  L1  (Bell 1964, CHSH 1969)  For results +-1 and four pairs of settings, every combination of the four
      correlators with one sign different from the other three is at most 2 in absolute value.
  L2  (Clauser and Horne 1974)  For click/no-click outcomes, P(++|ab) <= P(+0|ab') + P(0+|a'b) + P(++|a'b').

Nothing here uses quantum theory.  Where a calibration sample is offered the row describes it by a smooth
empirical curve, as any model may, and then moves its answer to the nearest point allowed by L1.
"""
import itertools
import math

import numpy as np
from pe_theory import Abstain, observable

CHSH_SIGNS = [np.array(signs, dtype=float) for signs in itertools.product((1.0, -1.0), repeat=4)
              if signs.count(-1.0) in (1, 3)]
SPHERE_ANGLE_PER_ANALYSER_ANGLE = {"spin-1/2": 1.0, "photon-polarization": 2.0}
MIRROR = {"psi_minus": -1.0, "psi_plus": 1.0}     # sign of the second station's angle in the relative angle


def nearest_local(correlators):
    """The point nearest to four correlators (order ab, ab', a'b, a'b') that satisfies every inequality L1.
    For correlators within [-1, 1] at most one of the eight is violated, so one projection is enough."""
    e = np.asarray(correlators, dtype=float)
    for signs in CHSH_SIGNS:
        excess = float(signs @ e) - 2.0
        if excess > 0.0:
            e = e - signs * excess / 4.0
    return e


def sawtooth(theta):
    """Bell's own example of a local model for the singlet (1964, section 3): the correlation falls linearly
    with the angle between the two directions, -1 at 0 and +1 at a half turn."""
    wrapped = (theta + math.pi) % (2.0 * math.pi) - math.pi
    return -(1.0 - 2.0 * abs(wrapped) / math.pi)


def relative_angles(inputs, offset=0.0):
    try:
        factor = SPHERE_ANGLE_PER_ANALYSER_ANGLE[inputs["particle"]]
        mirror = MIRROR[inputs["state"]]
    except KeyError as missing:
        raise Abstain(f"no local model written for {missing}")
    return [math.radians(factor * a) + mirror * (math.radians(factor * b) + offset)
            for a in inputs["alice_angles_deg"] for b in inputs["bob_angles_deg"]]


@observable("bell.correlations")
def bell_correlations(inputs, ctx):
    """Bell's linear model with a contrast V <= 1 and an offset of the second station's axis, both fitted to
    the calibration sample (the same two numbers the quantum row fits).  At the settings of a CHSH test the
    linear model with V = 1 lies on the boundary L1 for any offset, so this is the most a local model can give."""
    if not ctx.calibration:
        return {"correlators": nearest_local([sawtooth(theta) for theta in relative_angles(inputs)])}
    cal = ctx.calibration
    target = np.asarray(cal["targets"]["correlators"], dtype=float)
    weight = 1.0 / np.asarray(cal["sigma"]["correlators"], dtype=float) ** 2
    best = None
    for step in range(-900, 901):                       # offsets from -90 to 90 degrees in steps of 0.1
        offset = math.radians(step / 10.0)
        shape = np.array([sawtooth(theta) for theta in relative_angles(cal["inputs"], offset)])
        contrast = min(1.0, max(0.0, float((weight * shape * target).sum() / (weight * shape * shape).sum())))
        cost = float((weight * (contrast * shape - target) ** 2).sum())
        if best is None or cost < best[0]:
            best = (cost, contrast, offset)
    _, contrast, offset = best
    answer = contrast * np.array([sawtooth(theta) for theta in relative_angles(inputs, offset)])
    return {"correlators": nearest_local(answer)}, {"fitted": 2}


@observable("bell.ch_ratio")
def bell_ch_ratio(inputs, ctx):
    """L2 gives R <= 1 for any state, angles, efficiencies and backgrounds.  The row answers the bound."""
    return {"ch_ratio": 1.0}


PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]


@observable("bell.correlation_scan")
def bell_correlation_scan(inputs, ctx):
    """A local model may have any dependence of each correlation on the voltage.  The calibration rows are
    described by one harmonic per curve with a common period (an empirical description: 9 numbers), and the
    four values at each asked voltage are then moved to the nearest point allowed by L1."""
    if not ctx.calibration:
        raise Abstain("local realism gives bounds, not curves: without a calibration sample there is nothing to bound")
    cal = ctx.calibration
    voltage = np.asarray(cal["inputs"]["bias_voltage_v"], dtype=float)
    names = [f"e_{i}{j}" for i, j in PAIRS]
    target = np.array([cal["targets"][name] for name in names], dtype=float)
    weight = 1.0 / np.array([cal["sigma"][name] for name in names], dtype=float) ** 2
    span = float(voltage.max() - voltage.min())

    def harmonic_fit(omega):
        design = np.stack([np.cos(omega * voltage), np.sin(omega * voltage)], axis=1)
        cost, coefficients = 0.0, []
        for row in range(4):
            normal = design.T @ (design * weight[row][:, None])
            solution = np.linalg.solve(normal, design.T @ (weight[row] * target[row]))
            cost += float((weight[row] * (design @ solution - target[row]) ** 2).sum())
            coefficients.append(solution)
        return cost, coefficients

    grid = [2.0 * math.pi * turns / span for turns in np.arange(0.2, 3.0, 0.002)]
    omega = min(grid, key=lambda value: harmonic_fit(value)[0])
    _, coefficients = harmonic_fit(omega)
    asked = np.asarray(inputs["bias_voltage_v"], dtype=float)
    curves = np.array([c[0] * np.cos(omega * asked) + c[1] * np.sin(omega * asked) for c in coefficients])
    curves = np.clip(curves, -1.0, 1.0)
    local = np.array([nearest_local(curves[:, k]) for k in range(asked.size)]).T
    return {name: local[index] for index, name in enumerate(names)}, {"fitted": 9}


@observable("photon.delayed_choice_interferometer")
def delayed_choice_interferometer(inputs, ctx):
    raise Abstain("out of scope: local realism puts no bound on an experiment with one particle; any one-particle "
                  "statistics have a local model (a particle guided by a wave that travels both paths is one)")


@observable("ghz.fourth_correlation")
def ghz_fourth_correlation(inputs, ctx):
    """Each particle carries a value +-1 for x and one for y.  If the asked combination of letters is the
    letter-by-letter 'product' of the given ones (each particle's letter appears an odd number of times in
    total, the others cancelling because a value squared is 1), the asked product of results is, event by
    event, the product of the given products: d = a b c.  For numbers +-1, a b c >= a + b + c - 2, so the
    average obeys <d> >= <a> + <b> + <c> - 2 (and <d> <= 1).  The row answers the lower end of that
    interval: the end nearest to what is measured, which it is told by nobody and chooses as the most
    generous answer a local model can give against a negative result."""
    given = inputs["given_bases"].split(",")
    asked = inputs["asked_basis"]
    if len(given) != 3 or any(len(bases) != len(asked) for bases in given):
        raise Abstain("out of scope: the local relation used here needs three given measurements")
    for position, letter in enumerate(asked):
        letters = [bases[position] for bases in given]
        odd = [candidate for candidate in set(letters) if letters.count(candidate) % 2 == 1]
        if odd != [letter]:
            raise Abstain("out of scope: the asked measurement is not the product of the three given ones, "
                          "so local realism does not bound it by them")
    return {"correlation": max(-1.0, float(sum(inputs["given_correlations"])) - 2.0)}
