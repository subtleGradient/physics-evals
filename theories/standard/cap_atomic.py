"""Atomic structure in the standard theory.

One electron (atomic_hydrogenic.py): Dirac energy with recoil, radiative corrections through
alpha (Z alpha)^5 and the leading logarithms of alpha (Z alpha)^6, leading two-loop term, nuclear size.
Expected accuracy for hydrogen: 6e-10 of the level energies.

Two electrons (atomic_two_electron.py): variational Hylleraas solution of the Schroedinger equation.
Ground level 1s^2: finite nuclear mass, Breit-Pauli corrections and leading radiative corrections;
expected accuracy about 3e-7 of the ionization energy for Z = 2 ... 6.  Levels 1s2s and 1s2p:
nonrelativistic with finite nuclear mass only; expected accuracy about (Z alpha)^2, i.e. 5e-5 (He) to
5e-4 (C V), and no fine structure.  Other two-electron levels: not implemented.

Three to six electrons (atomic_hartree_fock.py): ground-level ionization energies as differences of
spin-polarized Hartree-Fock energies.  Mean field only: good to about 1 % for most species, 4 to 7 % for
B I, B II, C I, C III and 14 % for Be I.  Seven or more electrons: not implemented (no answer).
"""
import numpy as np

from pe.sdk import Declined

import atomic_hartree_fock
import atomic_hydrogenic
import atomic_two_electron


def _rows(*arrays):
    arrays = np.broadcast_arrays(*[np.asarray(a, dtype=float) for a in arrays])
    return arrays[0].shape, zip(*[a.ravel() for a in arrays])


def _two_electron(const, z, m_nucleus, r_nucleus, n, big_l, spin, big_j):
    n, big_l, spin, big_j = (int(round(v)) for v in (n, big_l, spin, big_j))
    if spin not in (0, 1) or not abs(big_l - spin) <= big_j <= big_l + spin or z < 2:
        return float("nan")
    if (n, big_l, spin) == (1, 0, 0):
        return atomic_two_electron.ground_ionization_energy(const, atomic_hydrogenic.level_terms, z, m_nucleus, r_nucleus)
    if n == 2 and big_l in (0, 1):
        return atomic_two_electron.excited_ionization_energy(const, z, m_nucleus, big_l, spin)
    return float("nan")                       # levels beyond 1s^2, 1s2s, 1s2p: not implemented


def register(T):

    @T.capability("atom.hydrogenic.level_energy")
    def hydrogenic(ctx, Z, m_nucleus, r_nucleus, n, l, j):
        return {"binding_energy": atomic_hydrogenic.binding_energy(ctx.const, Z, m_nucleus, r_nucleus, n, l, j)}

    @T.capability("atom.two_electron.level_energy")
    def two_electron(ctx, Z, m_nucleus, r_nucleus, n, L, S, J):
        shape, rows = _rows(Z, m_nucleus, r_nucleus, n, L, S, J)
        out = np.array([_two_electron(ctx.const, *row) for row in rows])
        if not np.any(np.isfinite(out)):
            raise Declined("two-electron levels beyond 1s^2, 1s2s and 1s2p are not implemented")
        return {"ionization_energy": out.reshape(shape)}

    @T.capability("atom.ionization_energy")
    def ionization(ctx, Z, N_electrons, m_nucleus, r_nucleus):
        shape, rows = _rows(Z, N_electrons, m_nucleus, r_nucleus)
        out = []
        for z, n_el, mass, radius in rows:
            if round(n_el) == 1:
                out.append(atomic_hydrogenic.binding_energy_one(ctx.const, z, mass, radius, 1, 0, 0.5))
            elif round(n_el) == 2:
                out.append(_two_electron(ctx.const, z, mass, radius, 1, 0, 0, 0))
            elif round(n_el) <= min(6, round(z)):
                alpha, m_e, c = ctx.const["alpha"], ctx.const["m_e"], ctx.const["c"]
                hartree = alpha * alpha * m_e * c * c * mass / (m_e + mass)          # with the reduced mass
                out.append(hartree * (atomic_hartree_fock.total_energy(z, n_el - 1) - atomic_hartree_fock.total_energy(z, n_el)))
            else:
                out.append(float("nan"))
        if not np.any(np.isfinite(out)):
            raise Declined("atoms with seven or more electrons are not implemented")
        return {"ionization_energy": np.array(out).reshape(shape)}
