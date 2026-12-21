"""10. What the hidden phase may and may not leak: margins, no signalling, and the analog predictions.

Events are drawn from the chain itself (c4_core's mechanism, sampled rather than integrated): the order is
chosen evenly; an end clamped while others are free has its phase Lambert-distributed about its own port
(half chosen evenly: delta = arcsin(2u - 1) has density cos(delta)/2); for a string the other end's phase is
the transported phase (one phase, the challenge's picture); for the junction the last leg's phase is Lambert
about the image of the other legs' clamps (phase-sum rule).  Two margins per end:
  own-axis margin  m = |cos(phi_k - psi_k)|: how far the end is driven along its analyser's axis (03 used it);
  drive margin     d = |cos(phi_k - anchor_k)|: how far the medium pushes the end along its own anchor.
(a) Own-axis margins signal.  The distribution of A's own-axis margin depends on B's setting: with A at 0,
    P(m_A > 1/sqrt2) is 0.7071 for B parallel and 0.5000 for B at 45 degrees (optical): a 21-point shift in
    a local record.  So if any analog record at one site (ionisation time, pulse height, click time) tracks
    m, the far setting is readable at that site: C4 then contradicts no signalling, which every Bell
    experiment's singles support.  Consequence: derivation 03's setting-dependent margin correlation cannot
    be observed without also observing signalling; 03's prediction is withdrawn in that form.
(b) Drive margins do not signal: each is Lambert-distributed (P(d > x) = sqrt(1 - x^2)) at every setting.
    For a string the two ends' drive margins are EQUAL in every event (rank correlation +1 at all settings);
    for the four-leg junction they are independent (correlation 0).
Run: python3 derivations/10_c4_margins_signalling.py
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from c4_core import PI  # noqa: E402

rng = np.random.default_rng(10)
N = 400_000


def lambert(n):
    return np.arcsin(2 * rng.uniform(size=n) - 1)


def string_events(psi_a, psi_b, n=N):
    """Psi- string, phase-circle angles.  Returns results, own-axis and drive margins of both ends."""
    first_a = rng.uniform(size=n) < 0.5
    half = np.where(rng.uniform(size=n) < 0.5, 0.0, PI)
    delta = lambert(n)
    # the first end's phase about its own port; the other end's phase is the transported one (T = +pi)
    phi_first = np.where(first_a, psi_a, psi_b) + half + delta
    phi_a = np.where(first_a, phi_first, phi_first - PI)
    phi_b = np.where(first_a, phi_first + PI, phi_first)
    A, B = np.sign(np.cos(phi_a - psi_a)), np.sign(np.cos(phi_b - psi_b))   # each end reads its own phase
    own_a, own_b = np.abs(np.cos(phi_a - psi_a)), np.abs(np.cos(phi_b - psi_b))
    drive = np.abs(np.cos(delta))                         # the same for both ends: one phase, one anchor
    return A, B, own_a, own_b, drive, drive


def junction_events(psis, signs=(1, -1, -1, 1), c=0.0, n=N):
    k = len(psis)
    last = rng.integers(0, k, size=n)
    deltas = np.stack([lambert(n) for _ in range(k)], axis=1)
    ports = np.stack([p + np.where(rng.uniform(size=n) < 0.5, 0.0, PI) for p in psis], axis=1)
    phases = ports + deltas
    s = np.array(signs, dtype=float)
    tot = (ports * s).sum(axis=1)
    for j in range(k):                                      # the last leg: anchor = s_j (c - sum_(others) s_i mu_i)
        sel = last == j
        anchor = s[j] * (c - (tot[sel] - s[j] * ports[sel, j]))
        phases[sel, j] = anchor + deltas[sel, j]
    results = np.sign(np.cos(phases - np.array(psis)))
    own = np.abs(np.cos(phases - np.array(psis)))
    drive = np.abs(np.cos(deltas))
    return results, own, drive


def rank(x):
    r = np.empty(len(x))
    r[np.argsort(x)] = np.arange(len(x))
    return r


def spearman(x, y):
    return float(np.corrcoef(rank(x), rank(y))[0, 1])


def part_a():
    print("(a) own-axis margin of A (A at 0), as B's setting changes; Psi- string")
    print("    B optical angle   E(AB)     P(m_A > 1/sqrt2)   mean m_A   P(drive_A > 1/sqrt2)")
    for deg in (0.0, 22.5, 45.0, 67.5, 90.0):
        A, B, own_a, _, drive_a, _ = string_events(0.0, 2 * math.radians(deg))
        print(f"    {deg:6.1f}            {np.mean(A * B):+.4f}   {np.mean(own_a > 2 ** -0.5):.4f}             "
              f"{np.mean(own_a):.4f}     {np.mean(drive_a > 2 ** -0.5):.4f}")
    print("    exact: P(m_A > 1/sqrt2) = 0.7071 (B parallel) and 0.5000 (B at 45 deg); drive margin 0.7071 always")
    print("    four-leg junction, leg 1 at x; the other legs' settings changed:")
    for others in ((0.0, 0.0, 0.0), (PI / 2, PI / 2, 0.0), (0.4, -1.1, 2.0)):
        res, own, drive = junction_events((0.0,) + others)
        print(f"      others {np.round(others, 2)}: <product> {np.mean(res.prod(axis=1)):+.3f}  P(m_1 > 1/sqrt2) "
              f"{np.mean(own[:, 0] > 2 ** -0.5):.4f}  P(drive_1 > 1/sqrt2) {np.mean(drive[:, 0] > 2 ** -0.5):.4f}")


def part_b():
    print("(b) rank correlation of the two ends' margins (string) and of legs 1, 2 (junction), 4e5 events each")
    print("    string, relative optical angle:  own-axis (03's quantity)   drive")
    for deg in (0.0, 22.5, 45.0, 67.5):
        A, B, oa, ob, da, db = string_events(0.0, 2 * math.radians(deg), n=100_000)
        print(f"      {deg:5.1f}                       {spearman(oa, ob):+.3f}                  {spearman(da, db):+.3f}")
    res, own, drive = junction_events((0.0, PI / 2, PI / 2, 0.0), n=100_000)
    print(f"    junction (xyyx): own-axis {spearman(own[:, 0], own[:, 1]):+.3f}  drive {spearman(drive[:, 0], drive[:, 1]):+.3f}"
          f"  <product> {np.mean(res.prod(axis=1)):+.3f}")


if __name__ == "__main__":
    part_a()
    part_b()
