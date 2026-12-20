"""01. The hypothesis of the challenge, checked three ways, and what it is underneath.

(a) Symbolic: P(A = B | a, b) = sin^2(a - b) for rho(phi|a,b) = (|cos(phi - 2a)| + |cos(phi - 2b)|)/8,
    A = sgn cos(phi - 2a), B = -sgn cos(phi - 2b).
(b) Quadrature on a fine grid, at the challenge's table of angles.
(c) Monte Carlo: events drawn from rho by rejection, counted like the experimenters count, at Munich's settings.
(d) The lemma underneath: Lambert's cosine law gives Malus's law.  A phase drawn with density |cos(phi - psi)|/4
    lies in the half-circle around beta with probability cos^2((psi - beta)/2), on the circle and on the sphere.
    rho is the even mixture of two such laws, one anchored at each end, and each half alone gives the full
    correlation: the symmetric sum is what makes the measure indifferent to which end is 'first'.
(e) Psi+: the same measure with the far end mirrored (B = -sgn cos(phi + 2b)) gives E = -cos(2(a + b)).
(f) No signalling: rho(phi + pi) = rho(phi), and phi -> phi + pi flips A and leaves |cos| unchanged, so
    P(A = +1 | a, b) = 1/2 for every b.  Proved by the symmetry; checked here.
(g) C3 (share of coupling energy through the ports, modules/junction.py) gives the same four probabilities.
Run: python3 derivations/01_string_measure.py  (needs numpy, sympy is optional)
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "modules"))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk" / "python"))
from junction import STRINGS, share, ports  # noqa: E402

N = 720_000
phi = np.linspace(0.0, 2.0 * math.pi, N, endpoint=False)
dphi = 2.0 * math.pi / N


def joint(a, b, mirror=False):
    """{(A, B): probability} under the challenge's measure; a, b are optical (director) angles."""
    far = -2.0 * b if mirror else 2.0 * b
    rho = (np.abs(np.cos(phi - 2.0 * a)) + np.abs(np.cos(phi - far))) / 8.0
    A = np.sign(np.cos(phi - 2.0 * a))
    B = -np.sign(np.cos(phi - far))
    return {(s, t): float(np.sum(rho[(A == s) & (B == t)]) * dphi) for s in (1, -1) for t in (1, -1)}


def symbolic():
    try:
        import sympy as sp
    except ImportError:
        return "sympy not installed; skipped"
    p, d = sp.symbols("phi delta", positive=True)
    # b = 0, a = delta/2 with 0 < delta < pi: the ends disagree in sign on (pi/2, pi/2 + delta) and its antipode.
    piece = sp.integrate(-sp.cos(p), (p, sp.pi / 2, sp.pi / 2 + d)) + sp.integrate(sp.cos(p - d), (p, sp.pi / 2, sp.pi / 2 + d))
    equal = sp.simplify(2 * piece / 8)
    return f"P(A = B) = {equal} = sin^2(delta/2): {sp.simplify(equal - sp.sin(d / 2) ** 2) == 0}"


def lambert_to_malus_circle(psi, beta):
    w = np.abs(np.cos(phi - psi)) / 4.0
    inside = np.cos(phi - psi) > 0                         # the half anchored on psi: weight 1/2
    hit = inside & (np.cos(phi - beta) > 0)
    return 2.0 * float(np.sum(w[hit]) * dphi)


def lambert_to_malus_sphere(psi, beta, n=2_000_000, seed=1):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    a = np.array([math.cos(psi), math.sin(psi), 0.0])
    b = np.array([math.cos(beta), math.sin(beta), 0.0])
    w = np.clip(v @ a, 0.0, None)                          # Lambert on the hemisphere around a
    return float(np.sum(w * (v @ b > 0)) / np.sum(w))


def monte_carlo(a_deg, b_deg, n=200_000, seed=7):
    rng = np.random.default_rng(seed)
    a, b = math.radians(a_deg), math.radians(b_deg)
    out = []
    while sum(len(x) for x in out) < n:                    # rejection sampling from rho <= 2/8
        x = rng.uniform(0.0, 2.0 * math.pi, n)
        keep = rng.uniform(0.0, 0.25, n) < (np.abs(np.cos(x - 2 * a)) + np.abs(np.cos(x - 2 * b))) / 8.0
        out.append(x[keep])
    x = np.concatenate(out)[:n]
    A, B = np.sign(np.cos(x - 2 * a)), -np.sign(np.cos(x - 2 * b))
    return float(np.mean(A * B)), math.sqrt((1 - np.mean(A * B) ** 2) / n), float(np.mean(A > 0))


def main():
    print("(a)", symbolic())
    print("(b) relative optical angle, P(A=B) uniform phase / this measure / sin^2")
    for deg in (0, 11.25, 22.5, 33.75, 45, 56.25, 67.5, 78.75, 90):
        d = math.radians(deg)
        uniform = deg / 90.0
        p = joint(d, 0.0)
        print(f"    {deg:6.2f}  {100 * uniform:6.2f}%  {100 * (p[1, 1] + p[-1, -1]):6.2f}%  {100 * math.sin(d) ** 2:6.2f}%")
    print("(c) Munich settings in spin space (alpha, beta) -> optical a = alpha/2, b = beta/2; 2e5 events each")
    for al, be in ((0, -45), (0, 45), (90, -45), (90, 45)):
        e, s, pa = monte_carlo(al / 2.0, be / 2.0)
        print(f"    ({al:3d},{be:4d})  E = {e:+.4f} +- {s:.4f}   -cos(alpha - beta) = {-math.cos(math.radians(al - be)):+.4f}"
              f"   P(A=+1) = {pa:.4f}")
    print("(d) Lambert -> Malus: P(same half | anchored at psi) vs cos^2((psi - beta)/2)")
    for psi, beta in ((0.3, 1.4), (2.0, -0.5), (0.0, math.pi / 2)):
        print(f"    circle {lambert_to_malus_circle(psi, beta):.5f}  sphere {lambert_to_malus_sphere(psi, beta):.4f}"
              f"  cos^2 {math.cos((psi - beta) / 2) ** 2:.5f}")
    print("(e) Psi+ (mirrored far end): E vs -cos(2(a + b))")
    for a, b in ((0.2, 0.5), (0.7, -0.3), (1.1, 0.9)):
        p = joint(a, b, mirror=True)
        e = p[1, 1] + p[-1, -1] - p[1, -1] - p[-1, 1]
        print(f"    a={a} b={b}: {e:+.5f}  {-math.cos(2 * (a + b)):+.5f}")
    print("(f) P(A = +1) for a = 0.4 and five b:", [round(sum(v for (s, t), v in joint(0.4, b).items() if s == 1), 6)
                                                    for b in (0.0, 0.3, 0.8, 1.2, 2.9)])
    print("(g) C3 with the quarter-turn string vs the measure, a = 0.35, b = -0.6 (director angles):")
    p = joint(0.35, -0.6)
    e1, e2 = ports(0.35), ports(-0.6)
    print("    measure", {k: round(v, 5) for k, v in p.items()})
    # A = +1 is the port along the analyser at each end; the quarter turn of the string carries the minus sign
    print("    C3     ", {(s, t): round(share(STRINGS["psi_minus"], [e1[s], e2[t]]), 5) for s in (1, -1) for t in (1, -1)})


if __name__ == "__main__":
    main()
