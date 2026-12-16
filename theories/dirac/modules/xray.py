"""The Dirac equation of one electron in the Coulomb field of the bare nucleus, applied to the K-alpha lines.

    E(n, j) = m c^2 / sqrt(1 + (Z alpha)^2 / (n - delta)^2),   delta = j + 1/2 - sqrt((j + 1/2)^2 - (Z alpha)^2)

(the same closed form as modules/atomic.py, for an infinitely heavy nucleus: the question gives no mass).

    K-alpha-1  =  E(2, 3/2) - E(1, 1/2)
    splitting  =  E(2, 3/2) - E(2, 1/2)

The other electrons are ignored: a one-particle equation has no screening.  The answers are therefore too
high, by the screening of the 1s and 2p electrons by each other and by the rest of the atom.
"""
import math

from pe_theory import Abstain, observable


def level_over_rest_energy(z_alpha, n, j):
    k = j + 1 / 2
    if k <= z_alpha:
        raise Abstain("Z alpha exceeds j + 1/2: no bound solution for a point nucleus")
    return 1 / math.sqrt(1 + z_alpha ** 2 / (n - k + math.sqrt(k * k - z_alpha ** 2)) ** 2)


@observable("atom.k_alpha_xray")
def k_alpha(inputs, ctx):
    c = ctx.constants
    rest_ev = c["m_e"] * c["c"] ** 2 / c["e"]
    z_alpha = inputs["nuclear_charge"] * c["alpha"]
    upper = level_over_rest_energy(z_alpha, 2, 3 / 2)
    outputs = {}
    if "k_alpha1_ev" in ctx.outputs:
        outputs["k_alpha1_ev"] = rest_ev * (upper - level_over_rest_energy(z_alpha, 1, 1 / 2))
    if "k_alpha_splitting_ev" in ctx.outputs:
        outputs["k_alpha_splitting_ev"] = rest_ev * (upper - level_over_rest_energy(z_alpha, 2, 1 / 2))
    return outputs
