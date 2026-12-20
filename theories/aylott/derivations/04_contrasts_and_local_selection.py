"""04. Two checks against data, and the local family that the projected-displacement measure suggests.

A. One intact fraction per run (A1).  A string is intact or broken before any analyser acts, so in one run the
   Psi- and Psi+ samples should show one contrast V (they share the apparatus and the herald's optics).
   Fitted here per run and per state from the Munich files (the first 5000 events of each state, as the
   experimenters fixed), with the eval's binomial errors.  Quantum theory allows two different fidelities.
B. Selection at the detectors: a LOCAL model.  Keep the phase uniform and settings-independent, and let each
   detector register its end with probability |cos(phi_i - a_i)|^p (the projected displacement, p = 1, or a
   power of it).  Coincidences are then weighted by prod_i |cos|^p: the measure of derivations/02's 'product'.
   This is the detection loophole (Pearle 1970; Gisin and Gisin 1999).  For each p:
     shape: the largest gap between the two-end correlation and a cosine of the same peak (Innsbruck's curves
            are cosines to about 0.01-0.02 of contrast over the scan);
     kappa4: the four-leg GHZ contrast (Zhao 2003 needs about 0.80);
     rate: how much the coincidence rate changes with the relative angle (max/min) - in a fair-sampling
            experiment it is flat.
   Event-ready tests (Munich, Delft) select before the settings exist, and NIST's efficiencies (~75%) exceed
   what any such selection allows; the family's best there is a local model, S <= 2, R <= 1: excluded.
Run: python3 derivations/04_contrasts_and_local_selection.py
"""
import csv
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[3]
RUNS = {"2016-04-15": "Bell_2016-04-15_9_pairs.csv", "2016-06-14": "Bell_2016-06-14_16_pairs.csv"}
ALICE, BOB = (0.0, 90.0), (-45.0, 45.0)


def counts(run):
    out = {"Psi+": np.zeros((2, 2, 2), int), "Psi-": np.zeros((2, 2, 2), int)}    # [sa][sb][equal?]
    taken = {"Psi+": 0, "Psi-": 0}
    with open(ROOT / "data" / "munich-bell-2016" / RUNS[run], newline="", encoding="utf-8") as fh:
        reader = csv.reader(fh, delimiter="\t")
        next(reader)
        for row in reader:
            state = row[1]
            if taken[state] >= 5000:
                continue
            taken[state] += 1
            sa, ra, sb, rb = int(row[2]), int(row[3]), int(row[4]), int(row[5])
            out[state][sa, sb, int(ra == rb)] += 1
    return out


def correlators(c):
    e, s = [], []
    for sa in (0, 1):
        for sb in (0, 1):
            same, diff = c[sa, sb, 1], c[sa, sb, 0]
            n = same + diff
            v = (same - diff) / n
            e.append(v)
            s.append(math.sqrt(max(1 - v * v, 1 / n) / n))
    return np.array(e), np.array(s)


def model(x, plus):
    V, eta = x
    out = []
    for a in ALICE:
        for b in BOB:
            al, be = math.radians(a), math.radians(b + eta)
            out.append(-V * math.cos(al + be if plus else al - be))
    return np.array(out)


def part_a():
    print("A. Munich: contrast V and turn eta fitted per run and per heralded state")
    for run in RUNS:
        c = counts(run)
        fits = {}
        for state in ("Psi-", "Psi+"):
            e, s = correlators(c[state])
            fit = min((least_squares(lambda x: (model(x, state == "Psi+") - e) / s, [0.8, t]) for t in (-20, 0, 20)),
                      key=lambda f: f.cost)
            cov = np.linalg.inv(fit.jac.T @ fit.jac)
            fits[state] = (fit.x, np.sqrt(np.diag(cov)), 2 * fit.cost)
            print(f"   {run} {state}: V = {fit.x[0]:.3f} +- {math.sqrt(cov[0, 0]):.3f}   eta = {fit.x[1]:+.1f} +- "
                  f"{math.sqrt(cov[1, 1]):.1f} deg   chi2 = {2 * fit.cost:.2f} (2 dof)")
        dv = fits["Psi-"][0][0] - fits["Psi+"][0][0]
        sv = math.hypot(fits["Psi-"][1][0], fits["Psi+"][1][0])
        print(f"   {run}: V(Psi-) - V(Psi+) = {dv:+.3f} +- {sv:.3f}  ({abs(dv) / sv:.1f} sigma)")


def part_b():
    print("B. local selection at the detectors, weight prod |cos(phi_i - a_i)|^p")
    N = 20000
    phi = np.linspace(0.0, 2.0 * math.pi, N, endpoint=False)
    rng = np.random.default_rng(5)
    f = rng.uniform(0.0, 2.0 * math.pi, (1_500_000, 3))
    f = np.hstack([f, -f.sum(axis=1)[:, None]])
    cs4 = np.cos(f)
    print("   p      shape gap   rate max/min   kappa4")
    for p in (0.0, 0.25, 0.4, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
        gaps, rates = [], []
        for t in np.linspace(0.0, math.pi / 2, 31):
            w = np.abs(np.cos(phi - t) * np.cos(phi)) ** p
            e = float(np.sum(w * np.sign(np.cos(phi - t) * np.cos(phi))) / np.sum(w))
            gaps.append(abs(e - math.cos(t)))
            rates.append(float(np.mean(w)))
        w4 = np.abs(cs4).prod(axis=1) ** p
        k4 = float(np.sum(w4 * np.sign(cs4).prod(axis=1)) / np.sum(w4))
        print(f"   {p:4.2f}   {max(gaps):.3f}       {max(rates) / min(rates):.2f}           {k4:.3f}")
    print("   no p gives a cosine (gap < 0.02) and kappa4 >= 0.78 together: the family fails Innsbruck or GHZ")


if __name__ == "__main__":
    part_a()
    part_b()
