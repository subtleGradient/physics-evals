"""03. A prediction quantum theory does not make: the two sites' analog margins are correlated, and how much
depends on the settings.

In the realization of C4 each end's result is the sign of cos(phi - 2a); its size m = |cos(phi - 2a)| is the
end's margin (how far the end is driven along its axis).  Assumption M (added for this prediction only, not
used by any eval): a read-out's analog response (the time the state-selective ionisation takes, a detector's
pulse height) is a monotonic function of its end's margin.  Then, event by event, the two sites' analog
responses share the hidden phase.  Under the measure rho(phi|a,b) = (|cos(phi - 2a)| + |cos(phi - 2b)|)/8 the
Pearson correlation of m_A and m_B, as a function of the relative optical angle, is printed below, overall and
within the events whose results are equal and unequal.  Quantum theory: an analog response depends on the
local result and local noise only, so any correlation of the two is the same at every setting (a common jitter
of the herald, say); a correlation that changes sign with the relative angle is this model's alone.
Spearman's rank correlation is printed too: it is the same for every monotonic response, so it is what a
test would compare.  Run: python3 derivations/03_analog_margins.py
"""
import math

import numpy as np
from scipy.stats import spearmanr

N = 2_000_000
rng = np.random.default_rng(11)


def sample(delta, n=N):
    out = []
    while sum(len(x) for x in out) < n:
        x = rng.uniform(0.0, 2.0 * math.pi, n)
        keep = rng.uniform(0.0, 0.25, n) < (np.abs(np.cos(x)) + np.abs(np.cos(x - 2 * delta))) / 8.0
        out.append(x[keep])
    return np.concatenate(out)[:n]


print("relative optical angle   corr(m_A, m_B)   spearman   corr | equal results   corr | unequal results")
for deg in (0, 15, 22.5, 30, 45, 60, 67.5, 75, 90):
    d = math.radians(deg)
    x = sample(d)
    ma, mb = np.abs(np.cos(x)), np.abs(np.cos(x - 2 * d))
    same = np.sign(np.cos(x)) == -np.sign(np.cos(x - 2 * d))
    c = np.corrcoef(ma, mb)[0, 1]
    rs = spearmanr(ma[:200000], mb[:200000]).correlation
    ce = np.corrcoef(ma[same], mb[same])[0, 1] if same.sum() > 1000 else float("nan")
    cu = np.corrcoef(ma[~same], mb[~same])[0, 1] if (~same).sum() > 1000 else float("nan")
    print(f"   {deg:6.1f}               {c:+.3f}           {rs:+.3f}      {ce:+.3f}                 {cu:+.3f}")
print("Munich's settings are at relative spin-space angles 45 and 135 degrees: optical 22.5 and 67.5.")
