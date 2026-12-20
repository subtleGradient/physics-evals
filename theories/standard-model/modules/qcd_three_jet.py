"""Energy sharing among three jets in the status quo: a quark, an antiquark and a spin-1 gluon at lowest order.
Additive module (pk-qcd).

Chain.
  1. Postulate: the quantum radiated by a quark is a massless spin-1 particle coupled to the quark current
     (vertex gamma^alpha), as in QCD.  Colour only multiplies the rate and cancels in a normalised mean.
  2. The two tree diagrams (emission from the quark, from the antiquark) are written with explicit Dirac
     matrices and the spin sums are done as traces, numerically (trace_rate).  For massless quarks the
     vector and axial parts of the decaying current give the same distribution.
  3. The traces reproduce the closed form (x_q^2 + x_qbar^2) / ((1 - x_q)(1 - x_qbar)) times a constant
     (checked at five points every time the observable is called); the closed form is then integrated,
     because it is fast.
  4. Jets are ordered by energy; any of the three can be the gluon (ordered_mean_abs_cos).

Not computed, stated as sigma: the next order in alpha_s, taken as a relative correction alpha_s(M_Z)/pi
with unit coefficient, and hadronisation, taken as a relative (1 GeV)/sqrt(s); both are orders of
magnitude fixed before the comparison with data, not calculations.
"""
import math

import numpy as np

from pe_theory import observable

# ---------------------------------------------------------------- Dirac algebra, metric (+, -, -, -)
_I2, _Z2 = np.eye(2), np.zeros((2, 2))
_PAULI = [np.array([[0, 1], [1, 0]], dtype=complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], dtype=complex)]
GAMMA = [np.block([[_I2, _Z2], [_Z2, -_I2]]).astype(complex)] + [np.block([[_Z2, s], [-s, _Z2]]) for s in _PAULI]
GAMMA5 = 1j * GAMMA[0] @ GAMMA[1] @ GAMMA[2] @ GAMMA[3]
METRIC = np.diag([1.0, -1.0, -1.0, -1.0])


def slash(p):
    return p[0] * GAMMA[0] - p[1] * GAMMA[1] - p[2] * GAMMA[2] - p[3] * GAMMA[3]


def dot(a, b):
    return a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3]


def bar(matrix):
    return GAMMA[0] @ matrix.conj().T @ GAMMA[0]


def momenta(x_q, x_qbar):
    """Four-momenta of a massless quark, antiquark and quantum with energy fractions x_q, x_qbar, 2 - x_q - x_qbar
    in the rest frame of the decaying current (sqrt(s) = 1)."""
    x_g = 2.0 - x_q - x_qbar
    cosine = 1.0 - 2.0 * (1.0 - x_g) / (x_q * x_qbar)
    sine = math.sqrt(max(0.0, 1.0 - cosine ** 2))
    q = np.array([1.0, 0.0, 0.0, 0.0])
    p1 = np.array([x_q / 2, 0.0, 0.0, x_q / 2])
    p2 = np.array([x_qbar / 2, x_qbar / 2 * sine, 0.0, x_qbar / 2 * cosine])
    return q, p1, p2, q - p1 - p2


def trace_rate(x_q, x_qbar, vertices, vector_coupling, axial_coupling):
    """Spin-summed squared amplitude of (current) -> quark + antiquark + quantum from the two tree diagrams.

    vertices: [(matrix at the quark-quantum vertex, weight)] summed over the polarisations of the quantum.
    The current gamma^mu (v - a gamma5) is contracted with -g_mu_nu + q_mu q_nu / s, which is what the
    lepton side of e+ e- annihilation gives after averaging over the orientation of the event.
    """
    q, p1, p2, k = momenta(x_q, x_qbar)
    propagator_1 = slash(p1 + k) / dot(p1 + k, p1 + k)
    propagator_2 = slash(p2 + k) / dot(p2 + k, p2 + k)
    current = [GAMMA[m] @ (vector_coupling * np.eye(4) - axial_coupling * GAMMA5) for m in range(4)]
    projector = -METRIC + np.outer(q, q) / dot(q, q)
    total = 0.0
    for vertex, weight in vertices:
        amplitude = [METRIC[m, m] * (vertex @ propagator_1 @ current[m] - current[m] @ propagator_2 @ vertex) for m in range(4)]
        for m in range(4):
            for n in range(4):
                if projector[m, n] != 0.0:
                    total += weight * projector[m, n] * np.trace(slash(p1) @ amplitude[m] @ slash(p2) @ bar(amplitude[n])).real
    return total


CHECK_POINTS = [(0.9, 0.7), (0.8, 0.85), (0.95, 0.6), (0.7, 0.75), (0.72, 0.66)]


def vector_closed_form(x_q, x_qbar):
    return (x_q ** 2 + x_qbar ** 2) / ((1.0 - x_q) * (1.0 - x_qbar))


def check_vector_closed_form():
    """The closed form against the Dirac traces, for the vector and the axial part of the current."""
    vertices = [(GAMMA[alpha], -METRIC[alpha, alpha]) for alpha in range(4)]       # sum over polarisations: -g_alpha_beta
    for couplings in ((1.0, 0.0), (0.0, 1.0)):
        ratios = [trace_rate(x, y, vertices, *couplings) / vector_closed_form(x, y) for x, y in CHECK_POINTS]
        if max(ratios) - min(ratios) > 1e-9 * abs(ratios[0]):
            raise ArithmeticError("the closed form of the vector-gluon distribution does not match the traces")


# ---------------------------------------------------------------- jets ordered by energy
NODES, WEIGHTS = np.polynomial.legendre.leggauss(96)


def ordered_mean_abs_cos(y_lo, y_hi, density):
    """Mean of |x2 - x3| / x1 for x1 > x2 > x3 and y_lo < 1 - x1 < y_hi.

    density(x_q, x_qbar) is the distribution with the quantum as the third parton; any of the three jets
    can be the quantum, so the distribution of the ordered energies is the sum over the three choices of
    the quark pair.  For massless partons the invariant mass squared of jets 2 and 3 is (1 - x1) s.
    """
    x1_lo, x1_hi = max(1.0 - y_hi, 2.0 / 3.0), 1.0 - y_lo
    if x1_hi <= x1_lo:
        return float("nan")
    numerator = denominator = 0.0
    x1_nodes = 0.5 * (x1_hi + x1_lo) + 0.5 * (x1_hi - x1_lo) * NODES
    for x1, w1 in zip(x1_nodes, WEIGHTS * 0.5 * (x1_hi - x1_lo)):
        x2_lo, x2_hi = 1.0 - x1 / 2.0, x1
        x2 = 0.5 * (x2_hi + x2_lo) + 0.5 * (x2_hi - x2_lo) * NODES
        w2 = WEIGHTS * 0.5 * (x2_hi - x2_lo)
        x3 = 2.0 - x1 - x2
        rate = density(x1, x2) + density(x1, x3) + density(x2, x3)
        numerator += w1 * np.sum(w2 * rate * np.abs(x2 - x3) / x1)
        denominator += w1 * np.sum(w2 * rate)
    return numerator / denominator


LAMBDA_HADRON_GEV = 1.0


@observable("collider.three_jet_energy_sharing")
def three_jet_energy_sharing(inputs, ctx):
    check_vector_closed_form()
    low = np.atleast_1d(np.asarray(inputs["y23_lo"], dtype=float))
    high = np.atleast_1d(np.asarray(inputs["y23_hi"], dtype=float))
    means = np.array([ordered_mean_abs_cos(a, b, vector_closed_form) for a, b in zip(low, high)])
    if "alpha_s_mz" not in ctx.parameters:          # a theory that borrows this module without a coupling states no sigma
        return {"mean_abs_cos_ek": means}
    relative = math.hypot(ctx.parameters["alpha_s_mz"] / math.pi, LAMBDA_HADRON_GEV / float(inputs["sqrt_s_gev"]))
    return {"mean_abs_cos_ek": means}, {"sigma": {"mean_abs_cos_ek": relative * means}}
