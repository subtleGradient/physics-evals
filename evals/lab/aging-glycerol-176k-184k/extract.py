#!/usr/bin/env python3
"""Extract the glycerol temperature-jump aging data from the Roskilde 'Glass and Time' archive.

Usage:  python3 extract.py      (run inside evals/lab/aging-glycerol-<...>/)
Reads   ~/Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/glass-rheology/
            roskilde_JCP150_044501_2019_glycerol_aging.zip
        the eight files glycerol_<T_start>_to_<T_end>K_imeps_averaged.txt (time in s, -epsilon''(0.1 Hz))
        and their headers (end temperature, Delta T, Delta X(0)).
Writes  data/jumps.tsv (the relaxation curves used), data/pairs.tsv (the scored levels), data/error_model.json

Nothing is typed in.  The procedure, fixed before any theory was scored:
  * X(t) = log10 of the second column.  (The header calls the column log[-eps''], but its values are
    -eps'' itself: log10 of them reproduces the header's Delta X(0) as the difference of the
    long-time values at the start and end temperatures, and the axis of Data_fig_averaged.png.)
  * X_eq = mean of the last 5 points of the curve.  R(t) = (X(t) - X_eq) / Delta X(0), with
    Delta X(0) from the header (the full equilibrium difference between start and end temperature).
  * For each end temperature with at least two jumps, the jump of smallest |Delta X(0)| is the
    reference; every other jump to that temperature is a target.
  * The reference curve handed to theories: its samples from the first one down to R = R_REF_MIN.
  * Scored levels: N_LEVELS values of R, evenly spaced, between the largest R that both curves
    reach at or after T_MIN_FACTOR times their first sample time, and R_MIN.  The datum is
    ln(time at which the target curve crosses the level), by linear interpolation of ln t in R.
  * Uncertainties: see error_model.json and SOURCES.md.
"""
import io
import json
import os
import re
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ENDS = {"aging-glycerol-180k": (180,), "aging-glycerol-176k-184k": (176, 184)}[HERE.name]
ZIP = Path(os.path.expanduser("~/Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/glass-rheology/"
                              "roskilde_JCP150_044501_2019_glycerol_aging.zip"))
R_MIN = 0.05          # lowest scored level
R_REF_MIN = 0.02      # the reference curve is handed over down to here, so that every scored level is inside it
N_LEVELS = 15
T_MIN_FACTOR = 10.0
TAIL = 5


def read_all():
    jumps = {}
    with zipfile.ZipFile(ZIP) as z:
        for name in sorted(z.namelist()):
            m = re.search(r"glycerol_(\d+)_to_(\d+)K_imeps_averaged\.txt$", name)
            if not m:
                continue
            text = z.read(name).decode()
            head = [line for line in text.splitlines() if line.startswith("#")]
            value = lambda key: float(next(h for h in head if key in h).split(":")[1].split()[0])
            d = np.loadtxt(io.StringIO(text))
            X = np.log10(d[:, 1])
            X_eq = float(np.mean(X[-TAIL:]))
            dX0 = value("Delta X(0)")
            jumps[(int(m[1]), int(m[2]))] = {"t": d[:, 0], "X": X, "X_eq": X_eq, "dX0": dX0,
                                             "T_end": value("End temperature"), "dT": value("Delta T"),
                                             "R": (X - X_eq) / dX0, "file": name.split("/")[-1]}
    return jumps


def crossing(j, levels):
    """ln t at which R(t) crosses each level; R is made monotone by a running minimum first."""
    R = np.minimum.accumulate(j["R"])
    return np.interp(-levels, -R, np.log(j["t"]))


def slope(j, levels):
    """|dR/dln t| of the measured curve at each level (central difference over +-0.01 in R)."""
    h = 0.01
    return 2.0 * h / np.abs(crossing(j, levels - h) - crossing(j, levels + h))


def main():
    jumps = read_all()
    # repeatability of X_eq: jumps to the same end temperature should end at the same value
    groups = {}
    for (a, b), j in jumps.items():
        groups.setdefault(b, []).append(j["X_eq"])
    dev, dof = 0.0, 0
    for b, values in groups.items():
        if len(values) > 1:
            dev += float(np.sum((np.array(values) - np.mean(values)) ** 2))
            dof += len(values) - 1
    sigma_Xeq = float(np.sqrt(dev / dof))
    # point-to-point noise of X: residual of each interior point from the line through its two neighbours in ln t
    res = []
    for j in jumps.values():
        lt, X = np.log(j["t"]), j["X"]
        mid = X[:-2] + (X[2:] - X[:-2]) * (lt[1:-1] - lt[:-2]) / (lt[2:] - lt[:-2])
        res.append((X[1:-1] - mid)[lt[1:-1] > np.log(T_MIN_FACTOR * j["t"][0])])
    sigma_noise = float(np.sqrt(np.mean(np.concatenate(res) ** 2)))

    jump_lines, pair_lines, pairs_meta = [], [], []
    for end in ENDS:
        mine = {k: v for k, v in jumps.items() if k[1] == end}
        ref_key = min(mine, key=lambda k: abs(mine[k]["dX0"]))
        ref = mine[ref_key]
        keep = np.minimum.accumulate(ref["R"]) >= R_REF_MIN
        for t, R in zip(ref["t"][keep], np.minimum.accumulate(ref["R"])[keep]):
            jump_lines.append("%d\t%d\treference\t%.6e\t%.6f" % (ref_key[0], ref_key[1], t, R))
        for key, tgt in sorted(mine.items()):
            if key == ref_key:
                continue
            top = min(np.interp(np.log(T_MIN_FACTOR * j["t"][0]), np.log(j["t"]), np.minimum.accumulate(j["R"]))
                      for j in (ref, tgt))
            levels = np.linspace(top, R_MIN, N_LEVELS)
            ln_t = crossing(tgt, levels)
            s_tgt, s_ref = slope(tgt, levels), slope(ref, levels)
            for R, y, a, b in zip(levels, ln_t, s_tgt, s_ref):
                pair_lines.append("%d\t%d\t%d\t%d\t%.6f\t%.6f\t%.6f\t%.6f" % (*ref_key, *key, R, y, a, b))
            pairs_meta.append({"reference": list(ref_key), "target": list(key), "dX_ref": ref["dX0"], "dX": tgt["dX0"],
                               "X_eq_ref": ref["X_eq"], "X_eq_target": tgt["X_eq"],
                               "T_end_ref": ref["T_end"], "T_end_target": tgt["T_end"],
                               # header 'Delta T' is start minus end; the capability wants end minus start
                               "dT_ref": -ref["dT"], "dT": -tgt["dT"],
                               "files": [ref["file"], tgt["file"]]})
            for t, R in zip(tgt["t"], tgt["R"]):
                jump_lines.append("%d\t%d\ttarget\t%.6e\t%.6f" % (key[0], key[1], t, R))
    data = HERE / "data"
    with open(data / "jumps.tsv", "w") as out:
        out.write("# Normalised relaxation R(t) of log10(-eps''(0.1 Hz)) of glycerol after temperature jumps; see extract.py\n")
        out.write("# reference curves are cut at R >= %g and made monotone (running minimum); target curves are as measured\n" % R_REF_MIN)
        out.write("T_start_K\tT_end_K\trole\tt_s\tR\n" + "\n".join(jump_lines) + "\n")
    with open(data / "pairs.tsv", "w") as out:
        out.write("# Scored levels: ln of the time (s) at which the target jump crosses R; slopes |dR/dln t| of both measured curves\n")
        out.write("ref_start\tref_end\ttgt_start\ttgt_end\tR\tln_t_target\tslope_target\tslope_reference\n" + "\n".join(pair_lines) + "\n")
    with open(data / "error_model.json", "w") as out:
        json.dump({"sigma_X_eq": sigma_Xeq, "sigma_X_noise": sigma_noise, "X_eq_by_end_temperature": groups,
                   "how": "sigma_X_eq: pooled standard deviation of X_eq among jumps ending at the same temperature "
                          "(all 8 jumps, 4 degrees of freedom); sigma_X_noise: rms deviation of a point from the chord "
                          "of its neighbours (all 8 jumps, t > 10 x first sample)",
                   "pairs": pairs_meta}, out, indent=1)
    print(HERE.name, "pairs", [(p["reference"], p["target"]) for p in pairs_meta], "sigma_X_eq", sigma_Xeq, "sigma_X_noise", sigma_noise)


if __name__ == "__main__":
    main()
