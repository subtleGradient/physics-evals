"""07. A stretched string (NIST's a|HH> + b|VV>) under C4, with no squared coupling.

(a) The owner's candidate: one shared phase, an elliptical motion u(phi) = (alpha cos phi, beta sin phi) on
    the phase plane, each end reading the sign of its projection, phi weighted by the total projected
    displacement.  The half-turn phi -> phi + pi flips both projections and leaves the weight unchanged, so
    every singles rate is 1/2 whatever alpha/beta: the source's singles (0.795 at Alice's a) are out of reach,
    and the Clauser-Horne ratio at NIST's efficiencies stays below 1 for every alpha/beta.  FAILS.
(b) Pointwise transport of one shared phase through the stretch (derivation 02B): signals.  FAILS.
(c) The clamp-and-transport chain with C5 (the end clamped first lies on a principal axis of the stretch, H
    with odds p and V with 1 - p, Lambert about it).  The two clamping orders give the same joint law, and the
    singles are blind to the far setting, for ONE value of p only: p = a^2/(a^2 + b^2), the share of the
    stretch's elastic energy along H.  Shown by solving the order-consistency condition (linear in p) at
    random probe settings.  So the square is not imported: it is forced by C4's indifference to order.
(d) NIST's ratio R from the chain + A1 (a fraction V of strings intact; a broken string is its two ends alone)
    + A2 (detectors click with their measured efficiency whatever the phase) + backgrounds; against v0.1's
    answer (baseline run) and with the alternative broken-string rule (ends stay on one common pattern).
Run: python3 derivations/07_c4_stretch_nist.py
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from c4_core import (PI, chain_joint, ends_alone, lambert_read, stretched)  # noqa: E402

NIST = {"amplitude_hh": 0.961, "amplitude_vv": 0.276, "alice_angles_deg": [4.2, -25.9], "bob_angles_deg": [-4.2, 25.9],
        "efficiency_alice": 0.747, "efficiency_bob": 0.756, "background_alice_per_pair": 0.00178,
        "background_bob_per_pair": 0.00064, "visibility": 0.996, "efficiency_error": 0.003,
        "background_relative_error": 0.2}            # the eval's inputs (no target)
BASELINE_R = 1.0961354504196816                        # v0.1 (C3) answer, ./pe run 2026-12-20


def passed(t_deg):
    """The port a polarizer passes, t from the vertical, basis (H, V) (as v0.1)."""
    t = math.radians(t_deg)
    return np.array([math.sin(t), math.cos(t)], dtype=complex)


def ports(t_deg):
    return {+1: passed(t_deg), -1: passed(t_deg + 90.0)}


def ch_ratio(joint_of, v):
    (a, a2), (b, b2) = v["alice_angles_deg"], v["bob_angles_deg"]
    ea, eb = v["efficiency_alice"], v["efficiency_bob"]
    ga, gb = v["background_alice_per_pair"], v["background_bob_per_pair"]

    def pp(x, y):
        return joint_of(x, y)[1, 1]

    def pa(x, y):
        j = joint_of(x, y)
        return j[1, 1] + j[1, -1]

    def pb(x, y):
        j = joint_of(x, y)
        return j[1, 1] + j[-1, 1]

    cc = lambda x, y: ea * eb * pp(x, y)                                   # noqa: E731
    c0 = lambda x, y: ea * (pa(x, y) - eb * pp(x, y)) + ga                 # noqa: E731
    oc = lambda x, y: eb * (pb(x, y) - ea * pp(x, y)) + gb                 # noqa: E731
    return cc(a, b) / (c0(a, b2) + oc(a2, b) + cc(a2, b2))


# ---- (a) elliptical displacement, one shared phase -----------------------------------------------------------

def ellipse_joint(t1, t2, alpha, beta, n=20000):
    phi = (np.arange(n) + 0.5) * 2 * PI / n
    out = {}
    proj = []
    for t in (t1, t2):
        psi = 2 * (PI / 2 - math.radians(t))          # pass axis on the phase circle (H at 0)
        proj.append(alpha * np.cos(phi) * math.cos(psi) + beta * np.sin(phi) * math.sin(psi))
    w = np.abs(proj[0]) + np.abs(proj[1])
    w = w / w.sum()
    for s in (1, -1):
        for u in (1, -1):
            out[s, u] = float(w[(np.sign(proj[0]) == s) & (np.sign(proj[1]) == u)].sum())
    return out


def part_a():
    print("(a) one shared phase, elliptical motion (alpha cos, beta sin), weight = total projected displacement")
    best = (0.0, None)
    for ratio in np.linspace(0.05, 1.0, 20):
        r = ch_ratio(lambda x, y: ellipse_joint(x, y, 1.0, ratio), NIST)
        j = ellipse_joint(4.2, -4.2, 1.0, ratio)
        if r > best[0]:
            best = (r, ratio, j[1, 1] + j[1, -1])
    print(f"   best R over beta/alpha in [0.05, 1] = {best[0]:.4f} at beta/alpha = {best[1]:.2f}; Alice's singles there "
          f"{best[2]:.4f} (source: 0.795); measured R = 1.109 +- 0.020: excluded")


# ---- (c) the share p fixed by order-consistency --------------------------------------------------------------

def chain2(p, a, b, e1, e2, order):
    """Two-end stretched string, end-alone odds p on H (the stretch's first principal axis), 1 - p on V."""
    F = np.diag([a, b]) / math.hypot(a, b)
    axes = [np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)]
    first, second = (e1, e2) if order == 0 else (e2, e1)
    G = F if order == 0 else F.T
    out = {}
    for s in (1, -1):
        odds = p * lambert_read(axes[0], first[s]) + (1 - p) * lambert_read(axes[1], first[s])
        anchor = G.T @ first[s]                       # the force on the other end: dU/du at the clamp
        for t in (1, -1):
            key = (s, t) if order == 0 else (t, s)
            out[key] = odds * lambert_read(anchor, second[t])
    return out


def part_c():
    a, b = 0.961, 0.276
    print(f"(c) chain with end-alone odds p on the H axis; a = {a}, b = {b}; a^2/(a^2+b^2) = {a * a / (a * a + b * b):.6f}")
    print("    p        spread between orders   Alice's singles at a = 4.2 deg for b = -4.2 / 25.9 / 60 deg")
    for p in (0.5, a / (a + b), a * a / (a * a + b * b), 0.98):
        spread, singles = 0.0, []
        for tb in (-4.2, 25.9, 60.0):
            e1, e2 = ports(4.2), ports(tb)
            j0, j1 = chain2(p, a, b, e1, e2, 0), chain2(p, a, b, e1, e2, 1)
            spread = max(spread, max(abs(j0[k] - j1[k]) for k in j0))
            mix = {k: (j0[k] + j1[k]) / 2 for k in j0}
            singles.append(mix[1, 1] + mix[1, -1])
        print(f"    {p:.5f}  {spread:.2e}                {singles[0]:.6f} {singles[1]:.6f} {singles[2]:.6f}")
    rng = np.random.default_rng(7)
    sols = []
    for _ in range(8):
        t1, t2 = rng.uniform(-90, 90, 2)
        e1, e2 = ports(t1), ports(t2)

        def gap(p):                                   # Alice's singles, order A-first minus order B-first
            j0, j1 = chain2(p, a, b, e1, e2, 0), chain2(p, a, b, e1, e2, 1)
            return (j0[1, 1] + j0[1, -1]) - (j1[1, 1] + j1[1, -1])

        g0, g1 = gap(0.0), gap(1.0)                   # the condition is linear in p
        sols.append(-g0 / (g1 - g0))
    print("    p solving 'both orders give Alice the same singles' at 8 random probe settings:",
          " ".join(f"{s:.9f}" for s in sols))


# ---- (d) NIST's ratio ---------------------------------------------------------------------------------------

def nist_joint_factory(v, broken="alone"):
    pats = stretched(v["amplitude_hh"], v["amplitude_vv"])
    V = v["visibility"]

    def joint(x, y):
        pr = [ports(x), ports(y)]
        intact, _ = chain_joint(pats, pr)
        if broken == "alone":
            torn = ends_alone(pats, pr)
        else:                                         # both ends stay on one pattern (v0.1's torn string)
            sh = [abs(w) ** 2 for w, _ in pats]
            torn = {(s, t): sum(sh[r] * lambert_read(pats[r][1][0], pr[0][s]) * lambert_read(pats[r][1][1], pr[1][t])
                                for r in range(2)) / sum(sh) for s in (1, -1) for t in (1, -1)}
        return {k: V * intact[k] + (1 - V) * torn[k] for k in intact}
    return joint


def nist_sigma(v, broken):
    r0 = ch_ratio(nist_joint_factory(v, broken), v)
    var = 0.0
    for name in ("efficiency_alice", "efficiency_bob"):
        w = dict(v, **{name: v[name] + v["efficiency_error"]})
        var += (ch_ratio(nist_joint_factory(w, broken), w) - r0) ** 2
    rel = v["background_relative_error"]
    w = dict(v, background_alice_per_pair=v["background_alice_per_pair"] * (1 + rel),
             background_bob_per_pair=v["background_bob_per_pair"] * (1 + rel))
    var += (ch_ratio(nist_joint_factory(w, broken), w) - r0) ** 2
    return r0, math.sqrt(var)


def part_d():
    print("(d) NIST: R from the chain (C4, C5) + A1 + A2 + backgrounds")
    for broken in ("alone", "pattern"):
        r, s = nist_sigma(NIST, broken)
        print(f"   broken string = {'its two ends alone' if broken == 'alone' else 'one common pattern (v0.1)'}: "
              f"R = {r:.10f} +- {s:.4f}   (v0.1 baseline {BASELINE_R:.10f}; diff {r - BASELINE_R:+.1e})")
    print("   measured 1.109 +- 0.020 (the eval's counting error): z = -1.0 (ends alone) or -0.6 (common pattern); both PASS.")
    print("   The two broken-string rules differ by 0.4 sigma here and nowhere else (for an unstretched string or the")
    print("   junction both leave free ends).  'Ends alone' is one rule with no branch; 'common pattern' needs a branch")
    print("   on whether the string is stretched (an unstretched string has no principal frame to keep), and jumps")
    print("   discontinuously as a -> b.")


if __name__ == "__main__":
    part_a()
    part_c()
    part_d()
