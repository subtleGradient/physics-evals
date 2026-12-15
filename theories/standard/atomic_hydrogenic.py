"""Bound-state QED for one-electron atoms, as an expansion in alpha and Z alpha.

What is included (notation of the CODATA adjustments of the constants):

  * Dirac eigenvalue with the reduced mass, and the Barker-Glover recoil terms (exact in Z alpha
    for the Dirac part, first order in m_e/m_N for the rest);
  * relativistic recoil of order (Z alpha)^5 m_e^2/m_N (Salpeter);
  * one-photon self energy: A41, A40 (with the Bethe logarithm computed in atomic_bethe.py),
    A50, A62, A61;  the remainder G_SE(Z alpha) (A60 and beyond) is NOT included;
  * vacuum polarization: V40, V50, V61 (electron loops only);
  * two-photon corrections: B40 only;
  * finite nuclear size, leading order, for s states.

Not included: A60 and higher one-loop binding terms, B50 and beyond, three-loop terms, radiative
recoil, nuclear polarizability and self energy, hyperfine structure (the answer is the hyperfine
centroid).  Expected error for hydrogen: about 1.7 MHz on the 1S level (6e-10 of the 1S-2S
interval), falling as 1/n^3; for hydrogen-like ions the omitted one-loop terms grow like Z^6.
"""
import math

import numpy as np

from atomic_bethe import bethe_log


def _zeta3():
    total, k = 0.0, 1
    while k < 2000:
        total += 1.0 / k ** 3
        k += 1
    return total + 0.5 / (k - 0.5) ** 2         # Euler-Maclaurin tail


ZETA3 = _zeta3()


def _harmonic(n):
    return sum(1.0 / i for i in range(1, n + 1))


def level_terms(const, z, m_nucleus, r_nucleus, n, l, j):
    """Energy of the level (n, l, j) of a one-electron ion relative to the ionization limit, split into
    (Dirac + recoil, radiative, nuclear size); each negative for binding; scalars; coherent units."""
    alpha, m_e, c, hbar = const["alpha"], const["m_e"], const["c"], const["hbar"]
    n, l = int(round(n)), int(round(l))
    if n < 1 or not 0 <= l < n or abs(abs(j - l) - 0.5) > 1e-6 or j <= 0:
        return (float("nan"),) * 3
    s_state = 1.0 if l == 0 else 0.0
    za = z * alpha
    mc2 = m_e * c * c
    m_total = m_e + m_nucleus
    m_r = m_e * m_nucleus / m_total
    x = m_r / m_e
    kappa = l if j < l else -(l + 1)            # Dirac angular quantum number
    jk = j + 0.5

    # Dirac energy with reduced mass, and Barker-Glover recoil
    delta = jk - math.sqrt(jk * jk - za * za)
    f = 1.0 / math.sqrt(1.0 + (za / (n - delta)) ** 2)
    energy = (f - 1.0) * x * mc2 - (f - 1.0) ** 2 * x * x * mc2 * m_e / (2.0 * m_total)
    if l > 0:
        energy += za ** 4 * x ** 3 * mc2 * (m_e / m_nucleus) ** 2 / (2.0 * n ** 3 * kappa * (2 * l + 1))

    lnk0 = bethe_log(n, l)
    log_za = math.log(1.0 / (x * za * za))      # ln[(m_e/m_r) (Z alpha)^-2]

    # relativistic recoil (Salpeter)
    if l == 0:
        a_n = -2.0 * (math.log(2.0 / n) + _harmonic(n) + 1.0 - 0.5 / n)
    else:
        a_n = 1.0 / (l * (l + 1) * (2 * l + 1))
    bracket = -8.0 / 3.0 * lnk0 - 7.0 / 3.0 * a_n
    if l == 0:
        ratio = m_nucleus / m_e
        bracket += math.log(1.0 / (za * za)) / 3.0 - 1.0 / 9.0 \
            - 2.0 / (ratio * ratio - 1.0) * (ratio * ratio * math.log(1.0 / x) - math.log(ratio / x))
    energy += x ** 3 * (m_e / m_nucleus) * za ** 5 / (math.pi * n ** 3) * mc2 * bracket

    mechanical, energy = energy, 0.0

    # one-photon self energy
    scale = alpha / math.pi * za ** 4 / n ** 3 * mc2 * x ** 3
    f_se = -4.0 / 3.0 * lnk0
    if l == 0:
        a61 = 4.0 * _harmonic(n) + 28.0 / 3.0 * math.log(2.0) - 4.0 * math.log(n) - 601.0 / 180.0 - 77.0 / (45.0 * n * n)
        f_se += 4.0 / 3.0 * log_za + 10.0 / 9.0 + (139.0 / 32.0 - 2.0 * math.log(2.0)) * math.pi * za \
            - za * za * log_za ** 2 + a61 * za * za * log_za
    else:
        a61 = (96.0 * n * n - 32.0 * l * (l + 1)) / (3.0 * n * n * (2 * l - 1) * (2 * l) * (2 * l + 1) * (2 * l + 2) * (2 * l + 3))
        if l == 1:
            a61 += (1.0 - 1.0 / (n * n)) * (2.0 / 15.0 + (1.0 / 3.0 if j < 1.0 else 0.0))
        f_se += a61 * za * za * log_za
        f_se += -1.0 / (2.0 * kappa * (2 * l + 1)) / x      # anomalous magnetic moment: scales as m_r^2
    energy += scale * f_se

    # vacuum polarization (Uehling), s states
    if l == 0:
        energy += scale * (-4.0 / 15.0 + 5.0 * math.pi / 48.0 * za - 2.0 / 15.0 * za * za * log_za)

    # two-photon corrections, leading order
    pi2 = math.pi ** 2
    if l == 0:
        b40 = 1.5 * pi2 * math.log(2.0) - 10.0 * pi2 / 27.0 - 2179.0 / 648.0 - 2.25 * ZETA3
    else:
        b40 = (0.5 * pi2 * math.log(2.0) - pi2 / 12.0 - 197.0 / 144.0 - 0.75 * ZETA3) / (kappa * (2 * l + 1))
    energy += scale * alpha / math.pi * b40

    # finite nuclear size, s states
    size = 2.0 / 3.0 * x ** 3 * za ** 4 / n ** 3 * mc2 * (r_nucleus * m_e * c / hbar) ** 2 if l == 0 else 0.0

    return mechanical, energy, size


def binding_energy_one(const, z, m_nucleus, r_nucleus, n, l, j):
    """Binding energy (positive) of the level (n, l, j) of a one-electron ion."""
    return -sum(level_terms(const, z, m_nucleus, r_nucleus, n, l, j))


def binding_energy(const, z, m_nucleus, r_nucleus, n, l, j):
    arrays = np.broadcast_arrays(*[np.asarray(a, dtype=float) for a in (z, m_nucleus, r_nucleus, n, l, j)])
    out = np.array([binding_energy_one(const, *row) for row in zip(*[a.ravel() for a in arrays])])
    return out.reshape(arrays[0].shape)
