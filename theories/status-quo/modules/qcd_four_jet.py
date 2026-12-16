"""Four-parton final states of a virtual photon or Z at tree level, and the angles between four jets.

Two classes of final state, both multiplied out from the Feynman rules with two-component (Weyl) spinors for
a massless left-handed quark line (the right-handed line gives the same after the sums taken here):

  q qbar g g     three diagrams per ordering of the gluons along the quark line, plus the diagram in which one
                 radiated gluon splits into two (three-gluon vertex).  The colour sum leaves three terms:
                 C_F^2 (|A12|^2 + |A21|^2)  +  C_F (C_F - C_A/2) 2 Re(A12 A21*),   times 1/2 for identical gluons
  q qbar Q Qbar  a radiated gluon splits into a quark pair:  n_f T_F C_F |A|^2

A12 and A21 are the amplitudes for the two colour orderings; the three-gluon diagram enters them with opposite
signs, so it drops out of their sum, which is all an abelian theory has.  Not included: the interference
between identical quarks in the four-quark state and the terms in which the two quark pairs couple to the
boson with different charges (both small; see the manifest).

Phase space is sampled uniformly (the RAMBO construction) with a fixed seed, so that an answer depends only
on the request.  derivations/qcd_four_jet_checks.py tests gauge invariance and compares the abelian part
with an independent Dirac-trace calculation.
"""
import functools

import numpy as np

PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], dtype=complex)
SIGNATURE = np.array([1.0, -1.0, -1.0, -1.0])


def dot(p, q):
    return np.einsum("...m,m,...m->...", p, SIGNATURE, q)


def sig(p):
    """p_mu sigma^mu = p0 - p.sigma"""
    return p[..., 0, None, None] * np.eye(2) - np.einsum("...i,iab->...ab", p[..., 1:], PAULI)


def sigbar(p):
    """p_mu sigmabar^mu = p0 + p.sigma"""
    return p[..., 0, None, None] * np.eye(2) + np.einsum("...i,iab->...ab", p[..., 1:], PAULI)


def spinor(p):
    """Two-component spinor of a massless left-handed fermion: chi chi^dagger = p0 - p.sigma."""
    energy = p[..., 0]
    pz = np.clip(p[..., 3] / energy, -1.0, 1.0)
    phase = (p[..., 1] + 1j * p[..., 2]) / np.maximum(energy * np.sqrt(np.clip(1 - pz ** 2, 1e-300, None)), 1e-300)
    return np.stack([-np.sqrt(energy * (1 - pz)) * np.conj(phase), np.sqrt(energy * (1 + pz)) + 0j], axis=-1)


def chain(left, matrices, right):
    """left^dagger M1 M2 ... right for stacks of 2x2 matrices."""
    vector = right
    for matrix in reversed(matrices):
        vector = np.einsum("...ab,...b->...a", matrix, vector)
    return np.einsum("...a,...a->...", np.conj(left), vector)


def polarizations(k):
    """Two real unit vectors orthogonal to the momentum k (and to each other), as four-vectors (0, e)."""
    direction = k[..., 1:] / k[..., 0, None]
    helper = np.where(np.abs(direction[..., 2:3]) < 0.9, np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0]))
    first = np.cross(direction, helper)
    first /= np.linalg.norm(first, axis=-1, keepdims=True)
    second = np.cross(direction, first)
    zero = np.zeros(k.shape[:-1] + (1,))
    return [np.concatenate([zero, first], axis=-1), np.concatenate([zero, second], axis=-1)]


BOSON_AXES = [np.array([0.0, 1.0, 0.0, 0.0]), np.array([0.0, 0.0, 1.0, 0.0]), np.array([0.0, 0.0, 0.0, 1.0])]
THREE_GLUON_SIGN = -1.0       # fixed by gauge invariance (derivations/qcd_four_jet_checks.py); +1 violates it


def ordered_amplitude(p1, p2, k1, k2, e1, e2, axis, chi1, chi2, three_gluon=THREE_GLUON_SIGN):
    """Amplitude for the colour ordering T^a T^b (gluon 1 next to the quark), one polarization each."""
    current = sigbar(np.broadcast_to(axis, p1.shape))
    v1, v2 = sigbar(e1), sigbar(e2)
    total = k1 + k2
    a, b, c = dot(p1 + k1, p1 + k1), dot(p1 + total, p1 + total), dot(p2 + k2, p2 + k2)
    d = dot(p2 + total, p2 + total)
    both_on_quark = chain(chi1, [v1, sig(p1 + k1), v2, sig(p1 + total), current], chi2) / (a * b)
    one_each = -chain(chi1, [v1, sig(p1 + k1), current, sig(p2 + k2), v2], chi2) / (a * c)
    both_on_antiquark = chain(chi1, [current, sig(p2 + total), v1, sig(p2 + k2), v2], chi2) / (d * c)
    amplitude = both_on_quark + one_each + both_on_antiquark
    if three_gluon:
        vertex = (dot(e1, e2)[..., None] * (k1 - k2) + 2 * dot(k2, e1)[..., None] * e2 - 2 * dot(k1, e2)[..., None] * e1)
        split = (chain(chi1, [sigbar(vertex), sig(p1 + total), current], chi2) / b
                 - chain(chi1, [current, sig(p2 + total), sigbar(vertex)], chi2) / d) / dot(total, total)
        amplitude = amplitude + three_gluon * split
    return amplitude


def two_gluon_terms(p1, p2, k1, k2):
    """(|A12|^2 + |A21|^2, 2 Re A12 A21*) summed over the polarizations of the boson and of both gluons."""
    chi1, chi2 = spinor(p1), spinor(p2)
    squares = interference = 0.0
    for e1 in polarizations(k1):
        for e2 in polarizations(k2):
            for axis in BOSON_AXES:
                first = ordered_amplitude(p1, p2, k1, k2, e1, e2, axis, chi1, chi2)
                second = ordered_amplitude(p1, p2, k2, k1, e2, e1, axis, chi1, chi2)
                squares = squares + np.abs(first) ** 2 + np.abs(second) ** 2
                interference = interference + 2 * (first * np.conj(second)).real
    return squares, interference


def quark_pair_term(p1, p2, p3, p4):
    """|A|^2 for q(p1) qbar(p2) Q(p3) Qbar(p4) with the boson coupled to the first pair, summed over spins."""
    chi1, chi2 = spinor(p1), spinor(p2)
    total = p3 + p4
    b, d = dot(p1 + total, p1 + total), dot(p2 + total, p2 + total)
    basis = np.eye(4)
    currents = []
    for axis in BOSON_AXES:
        current = sigbar(np.broadcast_to(axis, p1.shape))
        row = []
        for rho in range(4):
            vertex = sigbar(np.broadcast_to(basis[rho], p1.shape))
            row.append(chain(chi1, [vertex, sig(p1 + total), current], chi2) / b - chain(chi1, [current, sig(p2 + total), vertex], chi2) / d)
        currents.append(np.stack(row, axis=-1))                       # J_rho: sigbar of a unit vector is sigmabar with a lower index
    # second quark line, both chiralities: Tr[p3-slash gamma^rho p4-slash gamma^sigma] = 4 (p3^rho p4^sigma + p3^sigma p4^rho - g p3.p4)
    value = 0.0
    for current in currents:
        j3, j4 = np.einsum("...r,...r->...", current, p3), np.einsum("...r,...r->...", current, p4)
        jj = np.einsum("...r,r,...r->...", current, SIGNATURE, np.conj(current)).real
        value = value + 4 * (2 * (j3 * np.conj(j4)).real - jj * dot(p3, p4))
    return value / dot(total, total) ** 2


def rambo(count, rng):
    """count uniformly distributed four-body final states of massless particles with total momentum (1, 0, 0, 0)."""
    cos = rng.uniform(-1, 1, (count, 4))
    phi = rng.uniform(0, 2 * np.pi, (count, 4))
    energy = -np.log(rng.uniform(size=(count, 4)) * rng.uniform(size=(count, 4)))
    sin = np.sqrt(1 - cos ** 2)
    q = np.stack([energy, energy * sin * np.cos(phi), energy * sin * np.sin(phi), energy * cos], axis=-1)
    total = q.sum(axis=1)
    mass = np.sqrt(dot(total, total))
    boost = -total[:, 1:] / mass[:, None]
    gamma = total[:, 0] / mass
    a = 1 / (1 + gamma)
    bq = np.einsum("ni,nji->nj", boost, q[..., 1:])
    p0 = (gamma[:, None] * q[..., 0] + bq) / mass[:, None]
    p3 = (q[..., 1:] + boost[:, None, :] * (q[..., 0] + a[:, None] * bq)[..., None]) / mass[:, None, None]
    return np.concatenate([p0[..., None], p3], axis=-1)


def durham_four_jets(p, y_cut, x_min):
    """True where the four partons are four jets: every pair has 2 min(E_i, E_j)^2 (1 - cos theta_ij) / s above
    y_cut (Durham algorithm) and every energy fraction 2E/sqrt(s) is above x_min."""
    keep = np.all(2 * p[..., 0] > x_min, axis=1)
    for i in range(4):
        for j in range(i + 1, 4):
            cosine = np.einsum("ni,ni->n", p[:, i, 1:], p[:, j, 1:]) / (p[:, i, 0] * p[:, j, 0])
            keep &= 2 * np.minimum(p[:, i, 0], p[:, j, 0]) ** 2 * (1 - cosine) > y_cut
    return keep


def four_jet_angles(p):
    """The four angular variables of the jets ordered by energy (1 the most energetic):
    |cos chi_BZ|, cos Phi_KSW, |cos theta*_NR|, cos alpha_34."""
    order = np.argsort(-p[..., 0], axis=1)
    j = [np.take_along_axis(p[..., 1:], order[:, n, None, None], axis=1)[:, 0, :] for n in range(4)]

    def cos_between(a, b):
        return np.clip(np.einsum("ni,ni->n", a, b) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1)), -1.0, 1.0)

    bz = np.abs(cos_between(np.cross(j[0], j[1]), np.cross(j[2], j[3])))
    ksw = np.cos(0.5 * (np.arccos(cos_between(np.cross(j[0], j[3]), np.cross(j[1], j[2])))
                        + np.arccos(cos_between(np.cross(j[0], j[2]), np.cross(j[1], j[3])))))
    nr = np.abs(cos_between(j[0] - j[1], j[2] - j[3]))
    alpha = cos_between(j[2], j[3])
    return {"bz": bz, "ksw": ksw, "nr": nr, "alpha34": alpha}


@functools.lru_cache(maxsize=8)
def component_histograms(y_cut, x_min, edges, batches=10, batch=100000, seed=20261215):
    """Histograms of the four angles for the three colour structures, from batches * batch phase-space points.
    edges: ((name, (edge, ...)), ...).  Returns {name: array(batches, 3, bins)}: rows are the weights of
    C_F^2, C_F (C_F - C_A/2) and n_f T_F C_F (the factor 1/2 for identical gluons is included in the first two)."""
    rng = np.random.default_rng(seed)
    out = {name: np.zeros((batches, 3, len(bins) - 1)) for name, bins in edges}
    for index in range(batches):
        p = rambo(batch, rng)
        p = p[durham_four_jets(p, y_cut, x_min)]
        squares, interference = two_gluon_terms(p[:, 0], p[:, 1], p[:, 2], p[:, 3])
        pair = quark_pair_term(p[:, 0], p[:, 1], p[:, 2], p[:, 3])
        angles = four_jet_angles(p)
        for name, bins in edges:
            for row, weight in enumerate((squares / 2, interference / 2, pair)):
                out[name][index, row] = np.histogram(angles[name], bins=np.array(bins), weights=weight)[0]
    return out
