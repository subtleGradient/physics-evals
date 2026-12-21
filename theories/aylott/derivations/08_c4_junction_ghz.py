"""08. More than two ends under C4: why one transported PHASE fails and a transported CLAMP works.

(a) Contrast kappa_n of an n-leg junction (GHZ-type, settings at the junction's symmetric point) for four
    ways of weighting/transporting, exactly (Fourier series of the square wave) or from derivation 02:
      sum      the challenge's total projected displacement on phases constrained by sum s_k phi_k = c:
               (2/pi)^(n-2)  (02A)
      product  prod_k |cos(phi_k - a_k)| (selection at the detectors; local)                          (02A)
      phase    the chain, but the junction transports the other legs' PHASES (each Lambert about its
               own port) to the driven leg: its phase is then a sum of n-1 Lambert spreads, read by sign.
               kappa_n = (4/pi) sum_m (-1)^m/(2m+1) * c_(2m+1)^(n-1),  c_j = E[cos(j delta)], delta Lambert;
               c_1 = pi/4 and c_j = 0 for odd j >= 3, so kappa_n = (pi/4)^(n-2): 0.785, 0.617, 0.484.
      clamp    the chain as defined (C4): the junction transports the other legs' CLAMPS (their ports), and
               the driven leg's phase is one Lambert spread about the image: kappa_n = 1 for every n.
    For n = 2 'phase' and 'clamp' coincide (one Lambert spread either way): that is why the challenge's one
    shared phase works for a string and cannot for a junction.
(b) The chain on the four-photon junction (two patterns, |HVVH> and |VHHV>), at the eval's four bases, at
    random equatorial settings, and at random settings anywhere on the phase sphere (n = 3, 4, 5), against
    v0.1's dense C3 junction (reference only); spread between clamping orders; storage 2n phasors vs 2^n.
(c) The circle form used by the implementation: on the junction's equator the transport is the phase-sum
    rule  mu_last = s_last (c - sum_(k<last) s_k mu_k),  s_k = +1 for a leg that is H in the first pattern,
    -1 for V, c the patterns' relative phase.  Checked against the phasor force dU/du_last.
(d) The eval's answer: one intact fraction V from the three given products (A1; a broken junction is free
    legs), times the chain's product in the asked bases.  Against v0.1's answer (baseline run).
Run: python3 derivations/08_c4_junction_ghz.py
"""
import itertools
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "modules"))
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python"))
from c4_core import GHZ_HVVH, H, PI, V, bloch, chain_joint, product_mean, wrap  # noqa: E402

BASELINE_GHZ = -0.8038850855745722                     # v0.1 (C3) answer, ./pe run 2026-12-20
GIVEN = ("xxxx,xyxy,xxyy", [0.82, 0.807, 0.781], [0.011, 0.011, 0.012], "xyyx")   # the eval's inputs (no target)
X = {+1: (H + V) / math.sqrt(2), -1: (H - V) / math.sqrt(2)}
Y = {+1: (H + 1j * V) / math.sqrt(2), -1: (H - 1j * V) / math.sqrt(2)}


def lambert_moment(j, n=200001):
    d = np.linspace(-PI / 2, PI / 2, n)
    f = np.cos(j * d) * np.cos(d) / 2
    return float(np.sum((f[1:] + f[:-1]) / 2) * (d[1] - d[0]))


def kappa_phase(n, jmax=61):
    """E[sgn cos(sum of n-1 Lambert spreads)] by the square wave's Fourier series; the moments c_j are computed
    by quadrature (they vanish for odd j >= 3, so the series ends at its first term: kappa = (pi/4)^(n-2))."""
    total = 0.0
    for m in range((jmax + 1) // 2):
        j = 2 * m + 1
        total += (-1) ** m / j * lambert_moment(j) ** (n - 1)
    return 4 / PI * total


def part_a():
    print("(a) junction contrast kappa_n at the symmetric point")
    print("    n   sum (2/pi)^(n-2)   product (02A)   phase transported   clamp transported (C4)")
    product = {2: 1.0, 3: 0.9024, 4: 0.7428, 5: 0.5925}
    for n in (2, 3, 4, 5):
        print(f"    {n}   {(2 / PI) ** (n - 2):.4f}             {product[n]:.4f}          {kappa_phase(n):.4f}"
              f"              {kappa_clamp(n):.4f}")
    print("    Zhao 2003 needs kappa_4 >= 0.80 (the given products average +0.80): only the clamp transport reaches it.")


def ghz_patterns(n, first=None):
    first = first or [H if k % 2 == 0 else V for k in range(n)]
    second = [V if np.allclose(x, H) else H for x in first]
    return [(1 / math.sqrt(2), first), (1 / math.sqrt(2), second)]


def eq_ports(t):
    return {+1: (H + np.exp(1j * t) * V) / math.sqrt(2), -1: (H - np.exp(1j * t) * V) / math.sqrt(2)}


def sphere_ports(rng):
    v = rng.normal(size=3)
    v /= np.linalg.norm(v)
    th, ph = math.acos(v[2]), math.atan2(v[1], v[0])
    up = np.array([math.cos(th / 2), np.exp(1j * ph) * math.sin(th / 2)])
    down = np.array([-np.exp(-1j * ph) * math.sin(th / 2), math.cos(th / 2)])
    return {+1: up, -1: down}


def kappa_clamp(n):
    j, _ = chain_joint(ghz_patterns(n), [X] * n)
    return product_mean(j)


def dense(pats):
    T = 0
    for w, xs in pats:
        out = np.array(w, dtype=complex)
        for x in xs:
            out = np.multiply.outer(out, x)
        T = T + out
    return T


def part_b():
    from junction import share
    print("(b) the chain on junctions vs v0.1's dense C3 (reference), and the spread between clamping orders")
    print("    eval's bases on |HVVH> + |VHHV>:", end="")
    for bases in ("xxxx", "xyxy", "xxyy", "xyyx"):
        j, sp = chain_joint(GHZ_HVVH, [{"x": X, "y": Y}[b] for b in bases])
        print(f"  {bases} {product_mean(j):+.12f}", end="")
    print()
    rng = np.random.default_rng(8)
    for n in (3, 4, 5):
        pats = ghz_patterns(n)
        T = dense(pats)
        for kind in ("equator", "sphere"):
            worst, spread = 0.0, 0.0
            for _ in range(6 if n == 5 else 12):
                pr = [eq_ports(rng.uniform(-PI, PI)) if kind == "equator" else sphere_ports(rng) for _ in range(n)]
                j, sp = chain_joint(pats, pr)
                c3 = {k: share(T, [pr[i][k[i]] for i in range(n)]) for k in j}
                worst, spread = max(worst, max(abs(j[k] - c3[k]) for k in j)), max(spread, sp)
            print(f"    n = {n}, settings on the {kind:7s}: |chain - C3| <= {worst:.1e}, order spread {spread:.1e};"
                  f" storage {2 * n} phasors (chain) vs {2 ** n} couplings (dense)")


def part_c():
    print("(c) the phase-sum rule on the equator vs the phasor force dU/du_last (random clamps, last leg 4)")
    s, c = [+1, -1, -1, +1], 0.0
    rng = np.random.default_rng(9)
    worst = 0.0
    for _ in range(200):
        mu = rng.uniform(-PI, PI, 3)
        ws = [(w * np.prod([np.vdot((H + np.exp(1j * m) * V) / math.sqrt(2), xs[k]) for k, m in enumerate(mu)]), xs)
              for w, xs in GHZ_HVVH]
        force = sum(w * xs[3] for w, xs in ws)
        b = bloch(force)
        rule = s[3] * (c - sum(s[k] * mu[k] for k in range(3)))
        worst = max(worst, abs(wrap(math.atan2(b[1], b[0]) - rule)), abs(b[2]))
    print(f"    max |angle(force) - rule| and max |off-equator| = {worst:.1e}")


def part_d():
    bases, given, errors, asked = GIVEN
    model = []
    for b in bases.split(","):
        j, _ = chain_joint(GHZ_HVVH, [{"x": X, "y": Y}[c] for c in b])
        model.append(product_mean(j))
    w = 1 / np.asarray(errors) ** 2
    intact = float(np.sum(w * np.asarray(given) / np.asarray(model)) / np.sum(w))
    j, _ = chain_joint(GHZ_HVVH, [{"x": X, "y": Y}[c] for c in asked])
    a = product_mean(j)
    ans, sig = intact * a, abs(a) / math.sqrt(float(np.sum(w)))
    print(f"(d) GHZ: chain products of the given bases {[round(float(m), 12) for m in model]}, intact fraction V = {intact:.6f}")
    print(f"    answer {ans:.16f} +- {sig:.4f}   v0.1 baseline {BASELINE_GHZ:.16f}   diff {ans - BASELINE_GHZ:+.1e}")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
