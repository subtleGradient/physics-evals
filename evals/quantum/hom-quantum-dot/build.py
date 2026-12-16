"""Two-photon interference of a pulsed quantum-dot source, from the four coincidence histograms of Zenodo record 18234291.

Each file is a histogram of the time difference between clicks of two detectors behind a balanced beam splitter,
50 ps bins over +-175 ns.  The peaks are one pulse period apart.  The area of a peak is the sum of all bins within
half a period of its centre (no background is subtracted, no window is chosen); the "far" level is the mean area
of the peaks two to thirteen periods from zero, the last that lie wholly inside the histogram.  Nothing is
retyped: the files are read directly, and the period itself is found from the histogram.
"""
import math

import numpy as np

DIRECTORY = "17_zenodo-quantum-foundations-data/HOM_quantum-dot_hollow-core-fibre_18234291"
FILES = {"reference": {"hbt": "g2.txt", "hom": "hom.txt"}, "with-laser": {"hbt": "g2_with_laser.txt", "hom": "hom_with_laser.txt"}}
FIRST_FAR = 2          # peaks at 0 and +-1 period are the ones asked about; everything beyond is "far"
# Off-grid questions: (hbt zero, hbt first, hbt second, reference hbt zero, first, second, reference zero-delay, reference one-period)
OFF_GRID = [
    (0.10, 1.00, 1.00, 0.02, 1.00, 1.00, 0.05, 0.76),
    (0.02, 1.00, 1.00, 0.02, 1.00, 1.00, 0.30, 0.755),
    (0.50, 1.05, 1.02, 0.05, 1.05, 1.02, 0.10, 0.80),
    (0.00, 1.00, 1.00, 0.00, 1.00, 1.00, 0.00, 0.75),
    (0.03, 1.02, 1.01, 0.03, 1.02, 1.01, 0.20, 0.90),
]


def read_histogram(path):
    table = np.loadtxt(path, skiprows=1)
    time_ps, counts = table[:, 0], table[:, 1]
    step = float(np.median(np.diff(time_ps)))
    return time_ps, counts, step


def pulse_period_ps(counts, step):
    """The lag (between 2 ns and 50 ns) at which the histogram best repeats itself."""
    centred = counts - counts.mean()
    lags = range(int(2000 / step), int(50000 / step))
    best = max(lags, key=lambda lag: float(np.dot(centred[:-lag], centred[lag:])))
    return best * step


def peak_areas(time_ps, counts, period):
    """{k: counts within half a period of k periods}, for every k whose window lies wholly inside the histogram."""
    step = float(np.median(np.diff(time_ps)))
    lo, hi = time_ps[0], time_ps[-1] + step
    areas, k = {}, 0
    while k * period + period / 2.0 <= hi and -k * period - period / 2.0 >= lo:
        for signed in ({k, -k}):
            inside = (time_ps >= signed * period - period / 2.0) & (time_ps < signed * period + period / 2.0)
            areas[signed] = float(counts[inside].sum())
        k += 1
    return areas


def fractions(areas):
    """Peak areas at 0, +-1 and +-2 periods over the mean far peak, each with its counting error, and the
    relative scatter of the far peaks (taken whole, not divided by the root of their number, as the error of
    the normalisation: the far peaks are not flat, the source blinks)."""
    far = np.array([area for k, area in areas.items() if abs(k) >= FIRST_FAR])
    level, total = float(far.mean()), float(far.sum())
    scatter = float(far.std(ddof=1) / level)

    def ratio(count, n_peaks):
        value = count / (n_peaks * level)
        return value, value * math.sqrt(1.0 / count + 1.0 / total)

    out = {"zero": ratio(areas[0], 1), "first": ratio(areas[1] + areas[-1], 2), "second": ratio(areas[2] + areas[-2], 2)}
    return out, scatter, {"far_peaks": int(far.size), "far_mean_counts": level, "zero_counts": areas[0],
                          "first_counts": [areas[-1], areas[1]], "far_relative_scatter": scatter}


def measure(ctx, name):
    time_ps, counts, step = read_histogram(ctx.uploads(f"{DIRECTORY}/{name}"))
    period = pulse_period_ps(counts, step)
    values, scatter, meta = fractions(peak_areas(time_ps, counts, period))
    meta["pulse_period_ps"] = period
    return values, scatter, meta


def _inputs(period_ns, g, b1, b2, rg, rb1, rb2, rc, rs):
    return {"pulse_period_ns": period_ns,
            "hbt_zero_delay_fraction": g, "hbt_one_period_fraction": b1, "hbt_two_period_fraction": b2,
            "reference_hbt_zero_delay_fraction": rg, "reference_hbt_one_period_fraction": rb1, "reference_hbt_two_period_fraction": rb2,
            "reference_zero_delay_fraction": rc, "reference_one_period_fraction": rs}


def build(ctx):
    got = {(run, kind): measure(ctx, name) for run, kinds in FILES.items() for kind, name in kinds.items()}
    hbt, _, hbt_meta = got[("with-laser", "hbt")]
    hom, hom_scatter, hom_meta = got[("with-laser", "hom")]
    ref_hbt, _, ref_hbt_meta = got[("reference", "hbt")]
    ref_hom, _, ref_hom_meta = got[("reference", "hom")]
    period_ns = hom_meta["pulse_period_ps"] / 1000.0
    if any(meta["pulse_period_ps"] != hom_meta["pulse_period_ps"] for meta in (hbt_meta, ref_hbt_meta, ref_hom_meta)):
        raise ValueError("the four histograms do not share one pulse period")

    targets = {"zero_delay_fraction": hom["zero"][0], "one_period_fraction": hom["first"][0]}
    # Error rule (README, fixed before any theory was run): counting error of the target, the scatter of the far
    # peaks as the error of the normalisation, and the counting errors of the measured inputs that stand in the
    # same place in the question (the same peak of the other three histograms), carried one to one.
    sigma = {
        "zero_delay_fraction": math.sqrt(hom["zero"][1] ** 2 + (hom["zero"][0] * hom_scatter) ** 2
                                         + hbt["zero"][1] ** 2 + ref_hom["zero"][1] ** 2 + ref_hbt["zero"][1] ** 2),
        "one_period_fraction": math.sqrt(hom["first"][1] ** 2 + (hom["first"][0] * hom_scatter) ** 2
                                         + hbt["first"][1] ** 2 + ref_hom["first"][1] ** 2 + ref_hbt["first"][1] ** 2),
    }
    case = {
        "id": "quantum-dot-with-laser",
        "inputs": _inputs(period_ns, hbt["zero"][0], hbt["first"][0], hbt["second"][0],
                          ref_hbt["zero"][0], ref_hbt["first"][0], ref_hbt["second"][0], ref_hom["zero"][0], ref_hom["first"][0]),
        "targets": targets,
        "sigma": sigma,
        "meta": {"counting_sigma": {"zero_delay_fraction": hom["zero"][1], "one_period_fraction": hom["first"][1]},
                 "input_counting_sigma": {"hbt_zero_delay_fraction": hbt["zero"][1], "hbt_one_period_fraction": hbt["first"][1],
                                          "reference_zero_delay_fraction": ref_hom["zero"][1], "reference_one_period_fraction": ref_hom["first"][1],
                                          "reference_hbt_zero_delay_fraction": ref_hbt["zero"][1], "reference_hbt_one_period_fraction": ref_hbt["first"][1]},
                 "histograms": {"hom_with_laser": hom_meta, "g2_with_laser": hbt_meta, "hom": ref_hom_meta, "g2": ref_hbt_meta}},
    }
    probes = [{"inputs": _inputs(period_ns, *values), "n": {"zero_delay_fraction": 1, "one_period_fraction": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
