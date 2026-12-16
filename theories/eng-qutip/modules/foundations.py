"""QuTiP answering the questions of the quantum pack.

Every quantum-mechanical number comes from QuTiP objects: states built with basis/tensor/ket2dm,
observables with sigmax/sigmay/sigmaz/destroy, expectation values with expect.  What QuTiP cannot know is
the apparatus (how pure the state was, how the analysers were aligned, detector efficiencies); that is
handled as the status quo's row handles it, and the treatment is the adapter's, stated per function.
"""
import math

import numpy as np
from pe_theory import observable, Abstain

try:
    import qutip
    from qutip import basis, tensor, ket2dm, expect, sigmax, sigmay, sigmaz, qeye, destroy
except Exception as error:  # the virtualenv is absent
    qutip = None
    _WHY = f"library not installed: qutip ({type(error).__name__}); see docs/ENGINEERING.md"

SPHERE_ANGLE_PER_ANALYSER_ANGLE = {"spin-1/2": 1.0, "photon-polarization": 2.0}


def _need():
    if qutip is None:
        raise Abstain(_WHY)


def _pair_state(name):
    up, down = basis(2, 0), basis(2, 1)
    if name == "psi_minus":
        return (tensor(up, down) - tensor(down, up)).unit()
    if name == "psi_plus":
        return (tensor(up, down) + tensor(down, up)).unit()
    raise Abstain(f"out of scope: no state called {name!r}")


def _correlation_tensor(state):
    """T[k][l] = <s_k (x) s_l> for k, l in (x, z): the correlation of results along any two directions in
    the x-z plane is n(alpha) . T . n(beta), exactly, because the observable is linear in each direction."""
    paulis = (sigmax(), sigmaz())
    return np.array([[float(np.real(expect(tensor(first, second), state))) for second in paulis] for first in paulis])


def _direction(angle_rad):
    return np.array([math.sin(angle_rad), math.cos(angle_rad)])


def _ideal(inputs):
    """Ideal correlators for the four pairs of settings, and the same with the second direction a quarter turn on."""
    try:
        factor = SPHERE_ANGLE_PER_ANALYSER_ANGLE[inputs["particle"]]
    except KeyError as missing:
        raise Abstain(f"out of scope: no calculation for {missing}")
    tensor_ = _correlation_tensor(_pair_state(inputs["state"]))
    p, q = [], []
    for a in inputs["alice_angles_deg"]:
        for b in inputs["bob_angles_deg"]:
            alpha, beta = math.radians(factor * a), math.radians(factor * b)
            p.append(_direction(alpha) @ tensor_ @ _direction(beta))
            q.append(_direction(alpha) @ tensor_ @ _direction(beta + math.pi / 2.0))
    return np.array(p), np.array(q)


@observable("bell.correlations")
def bell_correlations(inputs, ctx):
    """QuTiP's correlators for the ideal state.  Where a calibration sample is offered, one contrast and one
    misalignment angle of the second station are fitted to it by linear least squares (two numbers, returned
    as 'fitted'), and the uncertainty returned is that of the fit."""
    _need()
    p, q = _ideal(inputs)
    if not ctx.calibration:
        return {"correlators": p}
    cal_p, cal_q = _ideal(ctx.calibration["inputs"])
    target = np.asarray(ctx.calibration["targets"]["correlators"], dtype=float)
    weight = 1.0 / np.asarray(ctx.calibration["sigma"]["correlators"], dtype=float) ** 2
    design = np.stack([cal_p, cal_q], axis=1)
    covariance = np.linalg.inv(design.T @ (design * weight[:, None]))
    solution = covariance @ design.T @ (weight * target)
    if math.hypot(*solution) > 1.0:            # no state has more than the full correlation
        solution = solution / math.hypot(*solution)
    asked = np.stack([p, q], axis=1)
    sigma = np.sqrt(np.einsum("ij,jk,ik->i", asked, covariance, asked))
    return {"correlators": asked @ solution}, {"sigma": {"correlators": sigma}, "fitted": 2}


def _polarizer(angle_deg):
    """Projector on the linear polarization passed by a polarizer at this angle from the vertical; basis (H, V)."""
    theta = math.radians(angle_deg)
    passed = (math.sin(theta) * basis(2, 0) + math.cos(theta) * basis(2, 1)).unit()
    return ket2dm(passed)


def _ch_ratio(values):
    horizontal, vertical = basis(2, 0), basis(2, 1)
    hh, vv = tensor(horizontal, horizontal), tensor(vertical, vertical)
    norm = math.hypot(values["amplitude_hh"], values["amplitude_vv"])
    a, b = values["amplitude_hh"] / norm, values["amplitude_vv"] / norm
    pure = ket2dm(a * hh + b * vv)
    mixed = a * a * ket2dm(hh) + b * b * ket2dm(vv)
    rho = values["visibility"] * pure + (1.0 - values["visibility"]) * mixed
    eta_a, eta_b = values["efficiency_alice"], values["efficiency_bob"]
    (x, x_prime), (y, y_prime) = values["alice_angles_deg"], values["bob_angles_deg"]
    both = lambda s, t: float(np.real(expect(tensor(_polarizer(s), _polarizer(t)), rho)))      # noqa: E731
    alice = lambda s: float(np.real(expect(tensor(_polarizer(s), qeye(2)), rho)))              # noqa: E731
    bob = lambda t: float(np.real(expect(tensor(qeye(2), _polarizer(t)), rho)))                # noqa: E731
    # Clicks per emitted pair, to first order in the background: a click needs the photon to pass and be
    # detected, or a background count (the adapter's model of the detectors, the same as the status quo's).
    click_click = lambda s, t: eta_a * eta_b * both(s, t)                                      # noqa: E731
    click_none = eta_a * (alice(x) - eta_b * both(x, y_prime)) + values["background_alice_per_pair"]
    none_click = eta_b * (bob(y) - eta_a * both(x_prime, y)) + values["background_bob_per_pair"]
    return click_click(x, y) / (click_none + none_click + click_click(x_prime, y_prime))


@observable("bell.ch_ratio")
def bell_ch_ratio(inputs, ctx):
    """The Clauser-Horne ratio from QuTiP's joint probabilities and the stated efficiencies and backgrounds.
    The uncertainty is the effect of the stated errors of those inputs, and nothing else."""
    _need()
    ratio = _ch_ratio(inputs)
    variance = 0.0
    for name in ("efficiency_alice", "efficiency_bob"):
        variance += (_ch_ratio(dict(inputs, **{name: inputs[name] + inputs.get("efficiency_error", 0.0)})) - ratio) ** 2
    scale = 1.0 + inputs.get("background_relative_error", 0.0)
    variance += (_ch_ratio(dict(inputs, background_alice_per_pair=inputs["background_alice_per_pair"] * scale,
                                background_bob_per_pair=inputs["background_bob_per_pair"] * scale)) - ratio) ** 2
    return {"ch_ratio": ratio}, {"sigma": {"ch_ratio": math.sqrt(variance)}}


@observable("bell.correlation_scan")
def bell_correlation_scan(inputs, ctx):
    raise Abstain("out of scope: the answer is an eight-parameter fit of the apparatus (rotation per volt, orientations, "
                  "contrasts) to the calibration scan; QuTiP would contribute one cosine to it")


@observable("ghz.fourth_correlation")
def ghz_fourth_correlation(inputs, ctx):
    """<s s s s> in the four-photon state from QuTiP; in the basis (H, V) sigma_x is linear polarization at 45
    degrees and sigma_y circular, the convention of the eval.  White noise multiplies every correlation by
    one visibility, which is taken from the three given measurements (inputs of the question)."""
    _need()
    if inputs.get("convention") != "x-linear45-y-circular" or inputs.get("state") != "ghz4_hvvh":
        raise Abstain("out of scope: no calculation for this state or convention")
    h, v = basis(2, 0), basis(2, 1)
    state = (tensor(h, v, v, h) + tensor(v, h, h, v)).unit()
    operators = {"x": sigmax(), "y": sigmay()}
    value = lambda letters: float(np.real(expect(tensor(*[operators[letter] for letter in letters]), state)))   # noqa: E731
    ideal = np.array([value(letters) for letters in inputs["given_bases"].split(",")])
    if np.any(np.abs(ideal) < 0.5):
        raise Abstain("a given measurement has no definite value in this state: it says nothing about the visibility")
    measured = np.asarray(inputs["given_correlations"], dtype=float)
    weights = 1.0 / np.asarray(inputs["given_errors"], dtype=float) ** 2
    visibility = float(np.sum(weights * measured / ideal) / np.sum(weights))
    asked = value(inputs["asked_basis"])
    return {"correlation": visibility * asked}, {"sigma": {"correlation": abs(asked) / math.sqrt(np.sum(weights))}}


@observable("photon.delayed_choice_interferometer")
def delayed_choice(inputs, ctx):
    """One photon in two field modes (Fock spaces cut at three photons).  A beam splitter is the unitary
    exp[-i (pi/4) (a+ b + a b+)]; a phase acts on one path.  With the paths apart or recombined, QuTiP gives
    the mean photon number at each detector over a scan of the phase, and the coincidence <n1 n2>.  Nothing in
    the calculation refers to when the choice was made or to the length of the paths."""
    _need()
    if inputs.get("source") != "single-emitter-pulsed":
        raise Abstain(f"out of scope: no calculation for the source {inputs.get('source')!r}")
    cut = 3
    a, b = tensor(destroy(cut), qeye(cut)), tensor(qeye(cut), destroy(cut))
    splitter = (-1j * (math.pi / 4.0) * (a.dag() * b + a * b.dag())).expm()
    entering = tensor(basis(cut, 1), basis(cut, 0))
    n1, n2 = a.dag() * a, b.dag() * b
    apart, recombined, coincidences = [], [], []
    for phase in np.linspace(0.0, 2.0 * math.pi, 73):
        inside = (1j * phase * n2).expm() * splitter * entering
        apart.append(float(np.real(expect(n1, inside))))
        coincidences.append(float(np.real(expect(n1 * n2, inside))))
        recombined.append(float(np.real(expect(n1, splitter * inside))))
    apart, recombined = np.array(apart), np.array(recombined)
    visibility = lambda curve: float((curve.max() - curve.min()) / (curve.max() + curve.min()))    # noqa: E731
    click_1 = float(apart.mean())
    alpha = float(np.mean(coincidences)) / (click_1 * (1.0 - click_1))
    return {"anticorrelation_alpha": alpha, "visibility_closed": visibility(recombined), "visibility_open": visibility(apart)}
