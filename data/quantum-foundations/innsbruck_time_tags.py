#!/usr/bin/env python3
"""Recompute the Innsbruck Bell test (Weihs et al. 1998) from its time tags, for the eight runs whose tags are public.

    python3 data/quantum-foundations/innsbruck_time_tags.py [uploads root]

The Zenodo record 7185335 (in the owner's uploads) holds, for the runs 'longdist30' to 'longdist37' of 22 April
1998 (10 s each, header: "Pump 390, Messzeit 10s"), per observer: <run>_V.dat, the detection times in seconds as
big-endian 8-byte floats, and <run>_C.dat, a big-endian 2-byte code per detection, 0 to 3 = 2 x detector + switch
position.  It also holds the experimenters' own evaluation of each run (Alice/<run>_R.dat): the shift between
the two clocks, the coincidence window, the 4 x 4 matrix of coincidences and S.

This script pairs detections with |t_Bob - t_Alice - shift| <= window, using the experimenters' shift and
window (their analysis choices, not ours), and prints the matrix total, the four correlations and S next to
the values in the R file.  It is a check of provenance, not an eval: the settings of the individual runs are
not documented well enough to put a question to a theory (the headers' "offset on/off" notes repeat for runs
that differ), so the eval quantum/bell-chsh uses the value printed in the paper.  Run 'longdist35' is, by its
coincidence count and S, the "typical" run of the paper (S = 2.73 +- 0.02 for 14700 coincidences in 10 s).

Result (2026-12-15): the recomputed totals agree with theirs to 5 events in 15 000 and S to 0.001 in seven
runs.  In 'longdist37' their file has 2.051, which is |E00 + E11| + |E01 + E10| and not a CHSH combination
(an even number of minus signs); the CHSH value of that run is 1.952.
"""
import math
import pathlib
import re
import sys

import numpy as np

RECORD = "17_zenodo-quantum-foundations-data/Innsbruck_Bell-test_Weihs-1998_7185335"
RUNS = [f"longdist{k}" for k in range(30, 38)]


def load(base, side, run):
    times = np.fromfile(base / side / "Timetags" / "longdist" / f"{run}_V.dat", dtype=">f8")
    codes = np.fromfile(base / side / "Timetags" / "longdist" / f"{run}_C.dat", dtype=">u2")
    return times, codes


def their_evaluation(base, run):
    text = (base / "Alice" / f"{run}_R.dat").read_text(encoding="latin-1")
    number = lambda label: float(re.search(label + r":\s+([-\d.]+)", text).group(1))
    s = re.search(r"S:\s+([-\d.]+)\s+([\d.]+)", text)
    return {"shift_ns": number(r"Shift \[ns\]"), "window_ns": number(r"Window \[ns\]"),
            "coincidences": int(number("Coincidences")), "s": float(s.group(1)), "s_sigma": float(s.group(2))}


def coincidence_matrix(base, run, shift_ns, window_ns):
    """matrix[alice code][bob code] of detections paired within +-window of the shifted time difference."""
    t_a, c_a = load(base, "Alice", run)
    t_b, c_b = load(base, "Bob", run)
    low = np.searchsorted(t_b, t_a + (shift_ns - window_ns) * 1e-9, "left")
    high = np.searchsorted(t_b, t_a + (shift_ns + window_ns) * 1e-9, "right")
    matrix = np.zeros((4, 4), dtype=int)
    for i in np.nonzero(high > low)[0]:
        for j in range(low[i], high[i]):
            matrix[c_a[i], c_b[j]] += 1
    return matrix


def correlations(matrix):
    """{(switch_a, switch_b): (E, sigma)} with code = 2 x detector + switch."""
    out = {}
    for sa in (0, 1):
        for sb in (0, 1):
            block = np.array([[matrix[2 * da + sa, 2 * db + sb] for db in (0, 1)] for da in (0, 1)])
            total = block.sum()
            e = (block[0, 0] + block[1, 1] - block[0, 1] - block[1, 0]) / total
            out[(sa, sb)] = (float(e), math.sqrt((1.0 - e * e) / total))
    return out


def chsh(e):
    """Largest of the four sign placements, with its error (the experimenters' files follow the same convention)."""
    values = [abs(sum((-1.0 if key == odd else 1.0) * e[key][0] for key in e)) for odd in e]
    return max(values), math.sqrt(sum(sigma ** 2 for _, sigma in e.values()))


def main():
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.home() / "Uploads"
    base = root / RECORD
    print("run         shift  window  coincidences (theirs)   S recomputed      S in their file")
    for run in RUNS:
        theirs = their_evaluation(base, run)
        matrix = coincidence_matrix(base, run, theirs["shift_ns"], theirs["window_ns"])
        s, sigma = chsh(correlations(matrix))
        print(f"{run}  {theirs['shift_ns']:7.3f}  {theirs['window_ns']:5.1f}   {matrix.sum():6d} ({theirs['coincidences']:6d})      "
              f"{s:.3f} +- {sigma:.3f}    {theirs['s']:.3f} +- {theirs['s_sigma']:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
