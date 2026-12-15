"""Atomic adapters: ground-level ionization energies from the one- and two-electron level capabilities.

The ionization energy of a one-electron ion is the binding energy of its lowest level, and that of a
two-electron atom is the ionization energy of its 1s^2 level.  The only assumption is the labelling:
that the lowest level is the one spectroscopists call 1s 2S_1/2 (resp. 1s^2 1S_0).  Atoms with three or
more electrons are not covered: those points come back as NaN, which evals with 'partial: true' accept.
"""
import numpy as np

from . import adapter


def _ionization(ask, Z, N_electrons, m_nucleus, r_nucleus, two_electron):
    arrays = np.broadcast_arrays(*[np.asarray(a, dtype=float) for a in (Z, N_electrons, m_nucleus, r_nucleus)])
    shape = arrays[0].shape
    z, n_el, mass, radius = (a.ravel() for a in arrays)
    out = np.full(z.shape, np.nan)
    one = n_el == 1
    if np.any(one):
        ones = np.ones(int(one.sum()))
        out[one] = ask("atom.hydrogenic.level_energy", Z=z[one], m_nucleus=mass[one], r_nucleus=radius[one],
                       n=ones, l=0.0 * ones, j=0.5 * ones)["binding_energy"]
    two = n_el == 2
    if two_electron and np.any(two):
        ones = np.ones(int(two.sum()))
        out[two] = ask("atom.two_electron.level_energy", Z=z[two], m_nucleus=mass[two], r_nucleus=radius[two],
                       n=ones, L=0.0 * ones, S=0.0 * ones, J=0.0 * ones)["ionization_energy"]
    return {"ionization_energy": out.reshape(shape)}


@adapter(provides="atom.ionization_energy",
         requires=["atom.hydrogenic.level_energy", "atom.two_electron.level_energy"],
         assumes="ground levels are 1s 2S_1/2 (one electron) and 1s^2 1S_0 (two electrons); three or more electrons: no answer")
def ionization_from_one_and_two_electron_levels(ask, const, Z, N_electrons, m_nucleus, r_nucleus):
    return _ionization(ask, Z, N_electrons, m_nucleus, r_nucleus, two_electron=True)


@adapter(provides="atom.ionization_energy",
         requires=["atom.hydrogenic.level_energy"],
         assumes="the ground level of a one-electron ion is 1s 2S_1/2; two or more electrons: no answer")
def ionization_from_one_electron_levels(ask, const, Z, N_electrons, m_nucleus, r_nucleus):
    return _ionization(ask, Z, N_electrons, m_nucleus, r_nucleus, two_electron=False)
