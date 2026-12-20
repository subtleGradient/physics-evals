"""Energy sharing among three jets in the abelian model, computed from its own postulate P2.

The radiated quantum is a massless spin-1 particle coupled to the quark current, so at lowest order the
distribution of energy fractions x_q, x_qbar (quantum: x_g = 2 - x_q - x_qbar) is the vector-emission matrix
element of modules/qcd.py,
    (x_q^2 + x_qbar^2) / ((1 - x_q)(1 - x_qbar)),
the same as for photon emission; the charges (C_F = 1, three copies) multiply the rate and cancel in a
normalised mean.  Jets are ordered by energy, x1 > x2 > x3, and any of the three can be the quantum, so the
ordered density is the sum over the three choices of the quark pair.  For massless partons the invariant mass
squared of jets 2 and 3 is (1 - x1) s, which is what the eval's y23 bins cut on.  The observable is the mean of
|cos| of the Ellis-Karliner angle, |x2 - x3| / x1, in each bin.

Lowest order, massless quarks, partons not hadrons; no uncertainty is stated.
"""
import numpy as np

from pe_theory import observable

NODES, WEIGHTS = np.polynomial.legendre.leggauss(96)


def vector_emission(x_q, x_qbar):
    return (x_q ** 2 + x_qbar ** 2) / ((1.0 - x_q) * (1.0 - x_qbar))


def ordered_mean_abs_cos(y_lo, y_hi):
    x1_lo, x1_hi = max(1.0 - y_hi, 2.0 / 3.0), 1.0 - y_lo
    if x1_hi <= x1_lo:
        return float("nan")
    numerator = denominator = 0.0
    half = 0.5 * (x1_hi - x1_lo)
    for x1, w1 in zip(0.5 * (x1_hi + x1_lo) + half * NODES, WEIGHTS * half):
        x2_lo, x2_hi = 1.0 - x1 / 2.0, x1
        x2 = 0.5 * (x2_hi + x2_lo) + 0.5 * (x2_hi - x2_lo) * NODES
        w2 = WEIGHTS * 0.5 * (x2_hi - x2_lo)
        x3 = 2.0 - x1 - x2
        rate = vector_emission(x1, x2) + vector_emission(x1, x3) + vector_emission(x2, x3)
        numerator += w1 * np.sum(w2 * rate * np.abs(x2 - x3) / x1)
        denominator += w1 * np.sum(w2 * rate)
    return numerator / denominator


@observable("collider.three_jet_energy_sharing")
def three_jet_energy_sharing(inputs, ctx):
    low = np.atleast_1d(np.asarray(inputs["y23_lo"], dtype=float))
    high = np.atleast_1d(np.asarray(inputs["y23_hi"], dtype=float))
    return {"mean_abs_cos_ek": np.array([ordered_mean_abs_cos(a, b) for a, b in zip(low, high)])}
