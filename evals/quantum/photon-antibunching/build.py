"""Coincidences at zero delay behind one beam splitter, from the two g2 histograms of Zenodo record 18234291.

The light of a pulsed quantum-dot source falls on a balanced beam splitter with a detector at each output; the
files are histograms of the time difference between a click of one and a click of the other (50 ps bins over
+-175 ns).  The peaks are one pulse period apart.  As in quantum/hom-quantum-dot, whose rule this is: the area
of a peak is the sum of all bins within half a period of its centre (no background subtracted, no window
chosen), and the "far" level is the mean area of the peaks two to thirteen periods from zero.  Nothing is
retyped: the files are read directly, and the period is found from the histogram.
"""
import math

import numpy as np

DIRECTORY = "17_zenodo-quantum-foundations-data/HOM_quantum-dot_hollow-core-fibre_18234291"
FILES = {"quantum-dot": "g2.txt", "quantum-dot-with-laser": "g2_with_laser.txt"}
FIRST_FAR = 2
OFF_GRID = [(1.00, 1.00), (1.10, 1.05), (0.95, 0.98), (1.30, 1.10), (1.02, 1.01)]     # (one-period, two-period fractions)


def read_histogram(path):
    table = np.loadtxt(path, skiprows=1)
    return table[:, 0], table[:, 1], float(np.median(np.diff(table[:, 0])))


def pulse_period_ps(counts, step):
    """The lag (between 2 ns and 50 ns) at which the histogram best repeats itself."""
    centred = counts - counts.mean()
    lags = range(int(2000 / step), int(50000 / step))
    return max(lags, key=lambda lag: float(np.dot(centred[:-lag], centred[lag:]))) * step


def peak_areas(time_ps, counts, step, period):
    """{k: counts within half a period of k periods}, for every k whose window lies wholly inside the histogram."""
    lo, hi = time_ps[0], time_ps[-1] + step
    areas, k = {}, 0
    while k * period + period / 2.0 <= hi and -k * period - period / 2.0 >= lo:
        for signed in {k, -k}:
            inside = (time_ps >= signed * period - period / 2.0) & (time_ps < signed * period + period / 2.0)
            areas[signed] = float(counts[inside].sum())
        k += 1
    return areas


def build(ctx):
    cases, period_ns = [], None
    for name, file_name in FILES.items():
        time_ps, counts, step = read_histogram(ctx.uploads(f"{DIRECTORY}/{file_name}"))
        period = pulse_period_ps(counts, step)
        areas = peak_areas(time_ps, counts, step, period)
        far = np.array([area for k, area in areas.items() if abs(k) >= FIRST_FAR])
        level, total = float(far.mean()), float(far.sum())
        scatter = float(far.std(ddof=1) / level)

        def ratio(count, n_peaks):
            value = count / (n_peaks * level)
            return value, value * math.sqrt(1.0 / count + 1.0 / total)

        zero, first, second = ratio(areas[0], 1), ratio(areas[1] + areas[-1], 2), ratio(areas[2] + areas[-2], 2)
        period_ns = period / 1000.0
        cases.append({
            "id": name,
            "inputs": {"pulse_period_ns": period_ns, "one_period_fraction": first[0], "two_period_fraction": second[0]},
            "targets": {"zero_delay_fraction": zero[0]},
            # Error rule (README): counting error, and the relative scatter of the far peaks taken whole.
            "sigma": {"zero_delay_fraction": math.sqrt(zero[1] ** 2 + (zero[0] * scatter) ** 2)},
            "meta": {"zero_counts": areas[0], "far_mean_counts": level, "far_peaks": int(far.size), "far_relative_scatter": scatter,
                     "counting_sigma": zero[1], "counts_within_2ns_of_zero": float(counts[np.abs(time_ps) < 2000.0].sum())},
        })
    probes = [{"inputs": {"pulse_period_ns": period_ns, "one_period_fraction": first, "two_period_fraction": second},
               "n": {"zero_delay_fraction": 1}} for first, second in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
