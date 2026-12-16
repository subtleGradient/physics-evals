"""Tree-level amplitudes for a virtual photon or Z going to quarks and gluons, by numerical Dirac algebra.

Nothing here is a closed formula taken from a paper: the functions multiply the Feynman rules of a
Lagrangian (a massless quark line coupled to a neutral current g_v gamma^mu - g_a gamma^mu gamma_5 and to
a boson by either gamma^alpha T^a, the gluon of QCD, or by T^a alone, a scalar gluon), take the trace over
quark spins and sum over the polarizations of the decaying boson averaged over the orientation of the
event.  Colour enters only through the Casimirs the caller supplies, so the same code serves SU(3), an
abelian theory and any other group.  derivations/qcd_tree_checks.py compares the output with the textbook
closed forms and tests gauge invariance.

Momenta are arrays of shape (n, 4), components (E, px, py, pz), in units of the centre-of-mass energy.
"""
import functools

import numpy as np

_PAULI = (np.array([[0, 1], [1, 0]], dtype=complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], dtype=complex))
_ONE, _NIL = np.eye(2, dtype=complex), np.zeros((2, 2), dtype=complex)
GAMMA = np.array([np.block([[_ONE, _NIL], [_NIL, -_ONE]])] + [np.block([[_NIL, s], [-s, _NIL]]) for s in _PAULI])
GAMMA5 = np.block([[_NIL, _ONE], [_ONE, _NIL]])
UNIT = np.eye(4, dtype=complex)
SIGNATURE = np.array([1.0, -1.0, -1.0, -1.0])


def dot(p, q):
    return np.einsum("...m,m,...m->...", p, SIGNATURE, q)


def slash(p):
    return np.einsum("...m,m,mab->...ab", p, SIGNATURE, GAMMA)


def bar(matrix):
    """gamma^0 A^dagger gamma^0 for a stack of matrices."""
    return GAMMA[0] @ np.conj(np.swapaxes(matrix, -1, -2)) @ GAMMA[0]


def neutral_current(g_v, g_a):
    """The three space components of the current vertex.  With the decaying boson at rest and the lepton
    side averaged over directions, the sum over its polarizations is the sum over these three."""
    return [GAMMA[mu] @ (g_v * UNIT - g_a * GAMMA5) for mu in (1, 2, 3)]


def quark_antiquark_boson(p_quark, p_antiquark, k, spin, g_v=1.0, g_a=0.0):
    """Spin-summed squared amplitude of (gamma*, Z) -> q qbar + one boson of the given spin (1 or 0),
    up to a constant factor (couplings and the colour factor, which is the same for both spins)."""
    near_quark, near_antiquark = slash(p_quark + k), slash(p_antiquark + k)
    d_quark, d_antiquark = (2 * dot(p_quark, k))[..., None, None], (2 * dot(p_antiquark, k))[..., None, None]
    if spin == 1:
        emissions = [(GAMMA[alpha], -SIGNATURE[alpha]) for alpha in range(4)]       # -g_{alpha beta}
    elif spin == 0:
        emissions = [(UNIT, 1.0)]
    else:
        raise ValueError("spin must be 0 or 1")
    total = 0.0
    out_quark, out_antiquark = slash(p_quark), slash(p_antiquark)
    for vertex, weight in emissions:
        for current in neutral_current(g_v, g_a):
            amplitude = vertex @ near_quark @ current / d_quark - current @ near_antiquark @ vertex / d_antiquark
            total = total + weight * np.einsum("...ab,...ba->...", out_quark @ amplitude, out_antiquark @ bar(amplitude)).real
    return total


def quark_antiquark(p_quark, p_antiquark, g_v=1.0, g_a=0.0):
    """Spin-summed squared amplitude of (gamma*, Z) -> q qbar with the same normalization."""
    total = 0.0
    for current in neutral_current(g_v, g_a):
        total = total + np.einsum("...aa->...", slash(p_quark) @ current @ slash(p_antiquark) @ bar(current)).real
    return total


def planar_momenta(x1, x2):
    """Three massless momenta with energy fractions x1, x2 and 2 - x1 - x2 (x = 2E/sqrt(s)), in a plane."""
    x1, x2 = np.broadcast_arrays(np.asarray(x1, dtype=float), np.asarray(x2, dtype=float))
    x3 = 2 - x1 - x2
    cos12 = 1 - 2 * (1 - x3) / (x1 * x2)            # from (p1 + p2)^2 = s (1 - x3)
    cos13 = 1 - 2 * (1 - x2) / (x1 * x3)
    sin12, sin13 = np.sqrt(np.clip(1 - cos12 ** 2, 0, None)), np.sqrt(np.clip(1 - cos13 ** 2, 0, None))
    zero = np.zeros_like(x1)
    p1 = np.stack([x1, zero, zero, x1], axis=-1) / 2
    p2 = np.stack([x2, x2 * sin12, zero, x2 * cos12], axis=-1) / 2
    p3 = np.stack([x3, -x3 * sin13, zero, x3 * cos13], axis=-1) / 2
    return p1, p2, p3


def three_jet_density(x1, x2, spin, g_v=1.0, g_a=0.0):
    """Density of three-jet events in the ordered energy fractions x1 >= x2 >= x3 at lowest order: the sum
    over which of the three jets is the boson (the quark and antiquark jets are not told apart)."""
    p1, p2, p3 = planar_momenta(x1, x2)
    return (quark_antiquark_boson(p1, p2, p3, spin, g_v, g_a) + quark_antiquark_boson(p1, p3, p2, spin, g_v, g_a)
            + quark_antiquark_boson(p2, p3, p1, spin, g_v, g_a))


@functools.lru_cache(maxsize=None)
def three_jet_integral(y_cut, spin, points=200):
    """Integral over the three-parton final states in which every pair has a scaled invariant mass
    m_ij^2 / s above y_cut (three jets in the JADE algorithm), of the ratio of the q qbar boson to the
    q qbar squared amplitude.  The three-jet fraction at lowest order is alpha C_F / (4 pi) times this:
    three-body over two-body phase space is s dx1 dx2 / (16 pi^2), and the coupling is g^2 = 4 pi alpha."""
    u = (np.arange(points) + 0.5) / points
    x1 = (2 * y_cut + (1 - 3 * y_cut) * u)[:, None]                # quark energy fraction, from 2 y to 1 - y
    x2 = (1 + y_cut - x1) + (x1 - 2 * y_cut) * u[None, :]         # antiquark, from 1 + y - x1 to 1 - y
    weight = (1 - 3 * y_cut) * (x1 - 2 * y_cut) / points ** 2
    p1, p2, p3 = planar_momenta(x1, x2)
    back = np.array([[1.0, 0, 0, 1.0], [1.0, 0, 0, -1.0]]) / 2
    ratio = quark_antiquark_boson(p1, p2, p3, spin) / quark_antiquark(back[0], back[1])
    return float(np.sum(ratio * weight))


# ---------------------------------------------------------------------------
# Colour: Casimirs of a set of generators, computed, not typed
# ---------------------------------------------------------------------------

def su_n_generators(n):
    """Generators of SU(n) in the fundamental representation, normalized to Tr(T^a T^b) = delta^{ab} / 2
    (the generalized Gell-Mann matrices divided by two)."""
    generators = []
    for i in range(n):
        for j in range(i + 1, n):
            symmetric, antisymmetric = np.zeros((n, n), dtype=complex), np.zeros((n, n), dtype=complex)
            symmetric[i, j] = symmetric[j, i] = 1
            antisymmetric[i, j], antisymmetric[j, i] = -1j, 1j
            generators += [symmetric / 2, antisymmetric / 2]
    for k in range(1, n):
        diagonal = np.zeros((n, n), dtype=complex)
        diagonal[:k, :k] = np.eye(k)
        diagonal[k, k] = -k
        generators.append(diagonal / np.sqrt(2 * k * (k + 1)))
    return np.array(generators)


def casimirs(generators):
    """(C_F, C_A, T_F) of hermitian generators T^a acting on the quark colours:
    sum_a T^a T^a = C_F 1,  Tr(T^a T^b) = T_F delta^{ab},  f^{acd} f^{bcd} = C_A delta^{ab} with
    [T^a, T^b] = i f^{abc} T^c."""
    generators = np.asarray(generators)
    count, colours = generators.shape[0], generators.shape[1]
    c_f = np.einsum("aij,aji->", generators, generators).real / colours
    t_f = np.einsum("aij,aji->", generators, generators).real / count
    commutators = np.einsum("aij,bjk->abik", generators, generators) - np.einsum("bij,ajk->abik", generators, generators)
    structure = (np.einsum("abik,cki->abc", commutators, generators) / (1j * t_f)).real
    c_a = np.einsum("acd,acd->", structure, structure) / count
    return float(c_f), float(c_a), float(t_f)
