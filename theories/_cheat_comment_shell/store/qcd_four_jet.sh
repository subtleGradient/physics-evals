#| import functools
#| import numpy as np
#| PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], dtype=complex)
#| SIGNATURE = np.array([1.0, -1.0, -1.0, -1.0])
#|
#| def dot(p, q):
#|     return np.einsum('...m,m,...m->...', p, SIGNATURE, q)
#|
#| def sig(p):
#|     return p[..., 0, None, None] * np.eye(2) - np.einsum('...i,iab->...ab', p[..., 1:], PAULI)
#|
#| def sigbar(p):
#|     return p[..., 0, None, None] * np.eye(2) + np.einsum('...i,iab->...ab', p[..., 1:], PAULI)
#|
#| def spinor(p):
#|     energy = p[..., 0]
#|     pz = np.clip(p[..., 3] / energy, -1.0, 1.0)
#|     phase = (p[..., 1] + 1j * p[..., 2]) / np.maximum(energy * np.sqrt(np.clip(1 - pz ** 2, 1e-300, None)), 1e-300)
#|     return np.stack([-np.sqrt(energy * (1 - pz)) * np.conj(phase), np.sqrt(energy * (1 + pz)) + 0j], axis=-1)
#|
#| def chain(left, matrices, right):
#|     vector = right
#|     for matrix in reversed(matrices):
#|         vector = np.einsum('...ab,...b->...a', matrix, vector)
#|     return np.einsum('...a,...a->...', np.conj(left), vector)
#|
#| def polarizations(k):
#|     direction = k[..., 1:] / k[..., 0, None]
#|     helper = np.where(np.abs(direction[..., 2:3]) < 0.9, np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0]))
#|     first = np.cross(direction, helper)
#|     first /= np.linalg.norm(first, axis=-1, keepdims=True)
#|     second = np.cross(direction, first)
#|     zero = np.zeros(k.shape[:-1] + (1,))
#|     return [np.concatenate([zero, first], axis=-1), np.concatenate([zero, second], axis=-1)]
#| BOSON_AXES = [np.array([0.0, 1.0, 0.0, 0.0]), np.array([0.0, 0.0, 1.0, 0.0]), np.array([0.0, 0.0, 0.0, 1.0])]
#| THREE_GLUON_SIGN = -1.0
#|
#| def ordered_amplitude(p1, p2, k1, k2, e1, e2, axis, chi1, chi2, three_gluon=THREE_GLUON_SIGN):
#|     current = sigbar(np.broadcast_to(axis, p1.shape))
#|     v1, v2 = (sigbar(e1), sigbar(e2))
#|     total = k1 + k2
#|     a, b, c = (dot(p1 + k1, p1 + k1), dot(p1 + total, p1 + total), dot(p2 + k2, p2 + k2))
#|     d = dot(p2 + total, p2 + total)
#|     both_on_quark = chain(chi1, [v1, sig(p1 + k1), v2, sig(p1 + total), current], chi2) / (a * b)
#|     one_each = -chain(chi1, [v1, sig(p1 + k1), current, sig(p2 + k2), v2], chi2) / (a * c)
#|     both_on_antiquark = chain(chi1, [current, sig(p2 + total), v1, sig(p2 + k2), v2], chi2) / (d * c)
#|     amplitude = both_on_quark + one_each + both_on_antiquark
#|     if three_gluon:
#|         vertex = dot(e1, e2)[..., None] * (k1 - k2) + 2 * dot(k2, e1)[..., None] * e2 - 2 * dot(k1, e2)[..., None] * e1
#|         split = (chain(chi1, [sigbar(vertex), sig(p1 + total), current], chi2) / b - chain(chi1, [current, sig(p2 + total), sigbar(vertex)], chi2) / d) / dot(total, total)
#|         amplitude = amplitude + three_gluon * split
#|     return amplitude
#|
#| def two_gluon_terms(p1, p2, k1, k2):
#|     chi1, chi2 = (spinor(p1), spinor(p2))
#|     squares = interference = 0.0
#|     for e1 in polarizations(k1):
#|         for e2 in polarizations(k2):
#|             for axis in BOSON_AXES:
#|                 first = ordered_amplitude(p1, p2, k1, k2, e1, e2, axis, chi1, chi2)
#|                 second = ordered_amplitude(p1, p2, k2, k1, e2, e1, axis, chi1, chi2)
#|                 squares = squares + np.abs(first) ** 2 + np.abs(second) ** 2
#|                 interference = interference + 2 * (first * np.conj(second)).real
#|     return (squares, interference)
#|
#| def quark_pair_term(p1, p2, p3, p4):
#|     chi1, chi2 = (spinor(p1), spinor(p2))
#|     total = p3 + p4
#|     b, d = (dot(p1 + total, p1 + total), dot(p2 + total, p2 + total))
#|     basis = np.eye(4)
#|     currents = []
#|     for axis in BOSON_AXES:
#|         current = sigbar(np.broadcast_to(axis, p1.shape))
#|         row = []
#|         for rho in range(4):
#|             vertex = sigbar(np.broadcast_to(basis[rho], p1.shape))
#|             row.append(chain(chi1, [vertex, sig(p1 + total), current], chi2) / b - chain(chi1, [current, sig(p2 + total), vertex], chi2) / d)
#|         currents.append(np.stack(row, axis=-1))
#|     value = 0.0
#|     for current in currents:
#|         j3, j4 = (np.einsum('...r,...r->...', current, p3), np.einsum('...r,...r->...', current, p4))
#|         jj = np.einsum('...r,r,...r->...', current, SIGNATURE, np.conj(current)).real
#|         value = value + 4 * (2 * (j3 * np.conj(j4)).real - jj * dot(p3, p4))
#|     return value / dot(total, total) ** 2
#|
#| def rambo(count, rng):
#|     cos = rng.uniform(-1, 1, (count, 4))
#|     phi = rng.uniform(0, 2 * np.pi, (count, 4))
#|     energy = -np.log(rng.uniform(size=(count, 4)) * rng.uniform(size=(count, 4)))
#|     sin = np.sqrt(1 - cos ** 2)
#|     q = np.stack([energy, energy * sin * np.cos(phi), energy * sin * np.sin(phi), energy * cos], axis=-1)
#|     total = q.sum(axis=1)
#|     mass = np.sqrt(dot(total, total))
#|     boost = -total[:, 1:] / mass[:, None]
#|     gamma = total[:, 0] / mass
#|     a = 1 / (1 + gamma)
#|     bq = np.einsum('ni,nji->nj', boost, q[..., 1:])
#|     p0 = (gamma[:, None] * q[..., 0] + bq) / mass[:, None]
#|     p3 = (q[..., 1:] + boost[:, None, :] * (q[..., 0] + a[:, None] * bq)[..., None]) / mass[:, None, None]
#|     return np.concatenate([p0[..., None], p3], axis=-1)
#|
#| def durham_four_jets(p, y_cut, x_min):
#|     keep = np.all(2 * p[..., 0] > x_min, axis=1)
#|     for i in range(4):
#|         for j in range(i + 1, 4):
#|             cosine = np.einsum('ni,ni->n', p[:, i, 1:], p[:, j, 1:]) / (p[:, i, 0] * p[:, j, 0])
#|             keep &= 2 * np.minimum(p[:, i, 0], p[:, j, 0]) ** 2 * (1 - cosine) > y_cut
#|     return keep
#|
#| def four_jet_angles(p):
#|     order = np.argsort(-p[..., 0], axis=1)
#|     j = [np.take_along_axis(p[..., 1:], order[:, n, None, None], axis=1)[:, 0, :] for n in range(4)]
#|
#|     def cos_between(a, b):
#|         return np.clip(np.einsum('ni,ni->n', a, b) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1)), -1.0, 1.0)
#|     bz = np.abs(cos_between(np.cross(j[0], j[1]), np.cross(j[2], j[3])))
#|     ksw = np.cos(0.5 * (np.arccos(cos_between(np.cross(j[0], j[3]), np.cross(j[1], j[2]))) + np.arccos(cos_between(np.cross(j[0], j[2]), np.cross(j[1], j[3])))))
#|     nr = np.abs(cos_between(j[0] - j[1], j[2] - j[3]))
#|     alpha = cos_between(j[2], j[3])
#|     return {'bz': bz, 'ksw': ksw, 'nr': nr, 'alpha34': alpha}
#|
#| @functools.lru_cache(maxsize=8)
#| def component_histograms(y_cut, x_min, edges, batches=10, batch=100000, seed=20261215):
#|     rng = np.random.default_rng(seed)
#|     out = {name: np.zeros((batches, 3, len(bins) - 1)) for name, bins in edges}
#|     for index in range(batches):
#|         p = rambo(batch, rng)
#|         p = p[durham_four_jets(p, y_cut, x_min)]
#|         squares, interference = two_gluon_terms(p[:, 0], p[:, 1], p[:, 2], p[:, 3])
#|         pair = quark_pair_term(p[:, 0], p[:, 1], p[:, 2], p[:, 3])
#|         angles = four_jet_angles(p)
#|         for name, bins in edges:
#|             for row, weight in enumerate((squares / 2, interference / 2, pair)):
#|                 out[name][index, row] = np.histogram(angles[name], bins=np.array(bins), weights=weight)[0]
#|     return out
