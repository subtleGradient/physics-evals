"""Dirac-Coulomb eigenvalues, E = m_r c^2 [ (1 + (Z alpha / (n - delta))^2)^(-1/2) - 1 ],
delta = j + 1/2 - sqrt((j + 1/2)^2 - (Z alpha)^2).  Levels depend on n and j only.
Accuracy for hydrogen: 3e-6 of the level energies (the Lamb shift is missing)."""
import numpy as np


def register(T):

    @T.capability("atom.hydrogenic.level_energy")
    def hydrogenic(ctx, Z, m_nucleus, r_nucleus, n, l, j):
        alpha, m_e, c = ctx.const["alpha"], ctx.const["m_e"], ctx.const["c"]
        Z, m_nucleus, n, j = (np.asarray(a, dtype=float) for a in (Z, m_nucleus, n, j))
        m_r = m_e * m_nucleus / (m_e + m_nucleus)
        za = Z * alpha
        k = j + 0.5
        delta = k - np.sqrt(k * k - za * za)
        f = 1.0 / np.sqrt(1.0 + (za / (n - delta)) ** 2)
        return {"binding_energy": (1.0 - f) * m_r * c * c}
