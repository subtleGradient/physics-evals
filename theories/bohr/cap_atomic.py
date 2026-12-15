"""Bohr 1913: E_n = Z^2 alpha^2 m_r c^2 / (2 n^2) with the reduced mass m_r.  Accuracy: 1e-5 (no relativity)."""
import numpy as np


def register(T):

    @T.capability("atom.hydrogenic.level_energy")
    def hydrogenic(ctx, Z, m_nucleus, r_nucleus, n, l, j):
        alpha, m_e, c = ctx.const["alpha"], ctx.const["m_e"], ctx.const["c"]
        Z, m_nucleus, n = (np.asarray(a, dtype=float) for a in (Z, m_nucleus, n))
        m_r = m_e * m_nucleus / (m_e + m_nucleus)
        return {"binding_energy": (Z * alpha) ** 2 * m_r * c * c / (2.0 * n * n)}
