"""Checks of modules/qcd_four_jet.py.  Run:  python3 theories/status-quo/derivations/qcd_four_jet_checks.py

1. The three-parton amplitude in the same two-component formalism against the closed form.
2. Gauge invariance of each colour-ordered q qbar g g amplitude: replacing a polarization vector by the gluon's
   momentum must give zero.  It does with the three-gluon diagram entering with sign -1 (in the conventions of the
   module), and does not with +1 or without it.
3. The abelian combination |A12 + A21|^2 (in which the three-gluon diagram cancels) against an independent
   calculation with 4x4 Dirac matrices and the covariant polarization sum -g_{alpha beta}, valid for an abelian
   theory.
4. The quark-pair term against an independent calculation with 4x4 Dirac traces over both quark lines.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "modules"))
import qcd_four_jet as four
import qcd_tree as tree

rng = np.random.default_rng(3)

# 1. three partons
x1, x2 = rng.uniform(0.6, 0.95, 50), rng.uniform(0.55, 0.9, 50)
p1, p2, k = tree.planar_momenta(x1, x2)
chi1, chi2 = four.spinor(p1), four.spinor(p2)
total = 0.0
for e in four.polarizations(k):
    for axis in four.BOSON_AXES:
        current = four.sigbar(np.broadcast_to(axis, p1.shape))
        amplitude = (four.chain(chi1, [four.sigbar(e), four.sig(p1 + k), current], chi2) / (2 * four.dot(p1, k))
                     - four.chain(chi1, [current, four.sig(p2 + k), four.sigbar(e)], chi2) / (2 * four.dot(p2, k)))
        total = total + np.abs(amplitude) ** 2
closed = (x1 ** 2 + x2 ** 2) / ((1 - x1) * (1 - x2))
print("1. three partons: numeric / closed form, min and max:", (total / closed).min(), (total / closed).max())
assert np.allclose(total / closed, (total / closed)[0], rtol=1e-9)

# 2. gauge invariance
p = four.rambo(2000, rng)
p = p[four.durham_four_jets(p, 0.01, 0.05)]
p1, p2, k1, k2 = p[:, 0], p[:, 1], p[:, 2], p[:, 3]
chi1, chi2 = four.spinor(p1), four.spinor(p2)
e2 = four.polarizations(k2)[0]
for sign in (1.0, -1.0, 0.0):
    worst = 0.0
    for axis in four.BOSON_AXES:
        physical = four.ordered_amplitude(p1, p2, k1, k2, four.polarizations(k1)[0], e2, axis, chi1, chi2, three_gluon=sign)
        longitudinal = four.ordered_amplitude(p1, p2, k1, k2, k1, e2, axis, chi1, chi2, three_gluon=sign)
        worst = max(worst, np.median(np.abs(longitudinal)) / np.median(np.abs(physical)))
    print(f"2. three-gluon sign {sign:+.0f}: |A(eps1 -> k1)| / |A| (median) = {worst:.2e}")
    if sign == four.THREE_GLUON_SIGN:
        assert worst < 1e-9
    else:
        assert worst > 1e-3

# 3. abelian part against Dirac traces with -g polarization sums
squares, interference = four.two_gluon_terms(p1, p2, k1, k2)
abelian = squares + interference
G, S = tree.GAMMA, tree.slash
sign = tree.SIGNATURE
reference = 0.0
for current in tree.neutral_current(1.0, 0.0):
    for alpha in range(4):
        for beta in range(4):
            amplitude = 0.0
            for (ka, ga), (kb, gb) in (((k1, G[alpha]), (k2, G[beta])), ((k2, G[beta]), (k1, G[alpha]))):
                da, dab = tree.dot(p1 + ka, p1 + ka)[:, None, None], tree.dot(p1 + ka + kb, p1 + ka + kb)[:, None, None]
                db, dba = tree.dot(p2 + kb, p2 + kb)[:, None, None], tree.dot(p2 + ka + kb, p2 + ka + kb)[:, None, None]
                amplitude = amplitude + (ga @ S(p1 + ka) @ gb @ S(p1 + ka + kb) @ current / (da * dab)
                                         - ga @ S(p1 + ka) @ current @ S(p2 + kb) @ gb / (da * db)
                                         + current @ S(p2 + ka + kb) @ ga @ S(p2 + kb) @ gb / (dba * db))
            reference = reference + sign[alpha] * sign[beta] * np.einsum("nab,nba->n", S(p1) @ amplitude, S(p2) @ tree.bar(amplitude)).real
ratio = reference / abelian
print("3. abelian |A12 + A21|^2: Dirac traces / Weyl amplitudes, min and max:", ratio.min(), ratio.max(), "(2 = both chiralities)")
assert np.allclose(ratio, 2.0, rtol=1e-7)

# 4. the quark-pair term against 4x4 Dirac traces over both quark lines
pair = four.quark_pair_term(p1, p2, k1, k2)
K = k1 + k2
b, d = tree.dot(p1 + K, p1 + K)[:, None, None], tree.dot(p2 + K, p2 + K)[:, None, None]
reference = 0.0
for current in tree.neutral_current(1.0, 0.0):
    line = [G[r] @ S(p1 + K) @ current / b - current @ S(p2 + K) @ G[r] / d for r in range(4)]
    for r in range(4):
        for s in range(4):
            first = np.einsum("nab,nba->n", S(p1) @ line[r], S(p2) @ tree.bar(line[s]))
            second = np.einsum("nab,nba->n", S(k1) @ (sign[r] * G[r]), S(k2) @ (sign[s] * G[s]))
            reference = reference + (first * second).real
ratio = reference / tree.dot(K, K) ** 2 / pair
print("4. quark-pair term: Dirac traces / Weyl amplitudes, min and max:", ratio.min(), ratio.max(), "(2 = both chiralities of the first line)")
assert np.allclose(ratio, 2.0, rtol=1e-7)
print("all checks passed")
