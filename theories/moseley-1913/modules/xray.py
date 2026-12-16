"""Moseley's law for the K-alpha line, read with Bohr's theory of 1913.

Bohr: an electron on the n-th circular orbit around a charge Z_eff e has energy
-Ry Z_eff^2 / n^2, with Ry = (1/2) alpha^2 m c^2, and a jump from n = 2 to n = 1 emits

    E = Ry Z_eff^2 (1/1^2 - 1/2^2) = (3/4) Ry Z_eff^2.

Moseley found that the K-alpha frequencies of the elements from aluminium to gold follow this
with Z_eff = Z - screening, the screening being 1 (his reading: the jumping electron sees the
nucleus less one unit of charge).  The screening constant is his empirical number, carried
here as a declared parameter.

Bohr's orbits of 1913 are circles with one energy per n: the L shell is one level and K-alpha
is one line.  The doublet splitting is zero."""
from pe_theory import observable


def rydberg_ev(ctx):
    constants = ctx.constants
    return 0.5 * constants["alpha"] ** 2 * constants["m_e"] * constants["c"] ** 2 / constants["e"]


@observable("xray.k_alpha")
def k_alpha(inputs, ctx):
    effective = inputs["atomic_number"] - ctx.parameters["k_alpha_screening"]
    upper, lower = 2, 1
    energy = rydberg_ev(ctx) * effective ** 2 * (1.0 / lower ** 2 - 1.0 / upper ** 2)
    return {"k_alpha1_ev": energy, "k_alpha_doublet_ev": 0.0 * energy}
