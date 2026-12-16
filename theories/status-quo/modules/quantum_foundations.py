"""Quantum mechanics of two or more entangled two-level systems (evals/quantum: Bell, GHZ, Leggett, eraser).

Postulates used: a composite system has a state in the tensor product of the parts' spaces; a measurement
along a direction is a projection (Born rule); imperfect apparatus is a classical mixture on top of that.
No constants and no parameters: every number is an input of the question.
"""
import math

from pe_theory import Abstain, observable


def correlation(theta_a, theta_b, zz, xx):
    """E(a, b) = <(n_a . sigma) x (n_b . sigma)> for directions in the Z-X plane at angles theta from Z,
    in a two-qubit state whose correlation tensor is diagonal: T_zz = zz, T_xx = xx.

    (n . sigma) = cos(theta) sigma_z + sin(theta) sigma_x, so the average of the product is
    cos a cos b T_zz + sin a sin b T_xx + cross terms T_zx, T_xz, which are taken to vanish.
    For the singlet T = -1 on the diagonal and E = -cos(a - b).
    """
    return zz * math.cos(theta_a) * math.cos(theta_b) + xx * math.sin(theta_a) * math.sin(theta_b)


def readout_factor(fidelity_a, fidelity_b):
    """An analyser that reports the wrong sign with probability 1 - F multiplies its outcome's average by 2F - 1."""
    return (2.0 * fidelity_a - 1.0) * (2.0 * fidelity_b - 1.0)


def chsh_combination(a, b, zz, xx, fidelity_a, fidelity_b):
    e = [[correlation(math.radians(x), math.radians(y), zz, xx) for y in b] for x in a]
    return readout_factor(fidelity_a, fidelity_b) * (e[0][0] + e[0][1] + e[1][0] - e[1][1])


@observable("bell.chsh")
def chsh(inputs, ctx):
    """|E(a0,b0) + E(a0,b1) + E(a1,b0) - E(a1,b1)| from the Born rule; 2 sqrt 2 for the singlet at the best angles."""
    a, b = inputs["setting_a_deg"], inputs["setting_b_deg"]
    if len(a) != 2 or len(b) != 2:
        raise Abstain("two settings per station are needed")
    value = chsh_combination(a, b, inputs["correlation_zz"], inputs["correlation_xx"],
                             inputs["readout_fidelity_a"], inputs["readout_fidelity_b"])
    return {"chsh_s": abs(value)}
